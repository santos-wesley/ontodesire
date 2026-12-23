#!/usr/bin/env python3
"""Which theories of desire do the axioms of published ontologies rule out?
Runs the test described in benchmark/PROTOCOL.md.

    python3 benchmark/run_benchmark.py --try               invented ontologies and the BDI Ontology
    python3 benchmark/run_benchmark.py --robot robot.jar   all of them; writes benchmark/RESULTS.md

The first needs audit/retrieve-sources.sh, and the second benchmark/retrieve.sh too.
ROBOT (https://robot.obolibrary.org) extracts the module of COSMO.

Requires: rdflib, owlready2 (bundles HermiT; needs Java).
"""
import argparse
import datetime
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import owlready2
import rdflib
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests"))
from reasoning import PROBE, merge, unsatisfiable  # noqa: E402

O = rdflib.Namespace("https://w3id.org/ontodesire#")
OBO = "http://purl.obolibrary.org/obo/"
NOTIONS = {"a disposition": O.Disposition, "something that happens": O.Occurrence, "a belief": O.Belief}
ASSUMPTION = (O.Disposition, OWL.disjointWith, O.Occurrence)

# name, file, term for desire, mapping, file with a further assumption
ONTOLOGIES = [
    ("MF, *wanting*", "audit/sources/MF.owl", OBO + "MF_0000045", "mf.ttl", None),
    ("MFOEM, *feeling of desire*", "audit/sources/MFOEM.owl", OBO + "MFOEM_000220", "mfoem.ttl", None),
    ("AddictO, *desire*", "benchmark/sources/addicto.owl", "http://addictovocab.org/ADDICTO_0001127", "addicto.ttl", None),
    ("BCIO, *subjective want*", "benchmark/sources/bcio.owl", "http://humanbehaviourchange.org/ontology/BCIO_050317", "bcio.ttl", None),
    ("SIO, *desire*", "benchmark/sources/sio.owl", "http://semanticscience.org/resource/SIO_000825", "sio.ttl", None),
    ("COSMO, `Desire`", "benchmark/sources/cosmo.owl", "http://micra.com/COSMO/COSMO.owl#Desire", "cosmo.ttl", None),
    ("BDI Ontology, `Desire`", "audit/sources/fossr-bdi.ttl", "https://w3id.org/fossr/ontology/bdi/Desire", "bdi.ttl",
     "audit/bridges/fossr-bdi-assumption.ttl"),
]

PREFIXES = """@prefix x: <https://example.org/invented#> . @prefix odsr: <https://w3id.org/ontodesire#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
CLASSES = PREFIXES + """x:Process a owl:Class . x:Tendency a owl:Class . x:Wanting a owl:Class ; rdfs:subClassOf x:Process .
x:Conviction a owl:Class ; rdfs:subClassOf x:Tendency . x:Operation a owl:Class ; owl:disjointWith x:Wanting .
"""
FULL = PREFIXES + """odsr:Occurrence owl:equivalentClass x:Process . odsr:Disposition owl:equivalentClass x:Tendency .
odsr:Belief owl:equivalentClass x:Conviction ."""
# name, classes, mapping, what the program has to find for the three notions
INVENTED = [
    ("Invented, with an axiom that separates them", CLASSES + "x:Process owl:disjointWith x:Tendency .", FULL,
     ["excluded", "not excluded", "excluded"]),
    ("Invented, without it", CLASSES, FULL, ["excluded with the assumption", "not excluded", "excluded with the assumption"]),
    ("Invented, with a mapping that is too narrow", CLASSES, PREFIXES + "x:Operation rdfs:subClassOf odsr:Occurrence .",
     ["not testable", "not testable", "not testable"]),
]


def ours():
    """The classes and axioms of OntoDesire as N-Triples, without the individuals and
    without the assumption; and {theory: (what a desire is, the notion that it uses)}."""
    g = merge([os.path.join(ROOT, f) for f in ("ontodesire-core.ttl", "ontodesire-commitments.ttl", "ontodesire-theories.ttl")])
    kinds = {}
    for theory, reading in g.subject_objects(O.readingClass):
        parts = set(Collection(g, g.value(g.value(reading, OWL.equivalentClass), OWL.intersectionOf))) - {O.Desire}
        kind = parts.pop()
        above = set(g.transitive_objects(kind, RDFS.subClassOf))
        uses = [n for n, c in NOTIONS.items() if c in above]
        if uses:
            kinds[str(theory)[len(str(O)):]] = (kind, uses[0])
    g.remove(ASSUMPTION)
    named = set(g.subjects(RDF.type, OWL.NamedIndividual)) - {O.WorldToMind, O.MindToWorld}
    skip, queue = set(named), [b for k in (OWL.AllDifferent, OWL.Axiom) for b in g.subjects(RDF.type, k)]
    while queue:
        b = queue.pop()
        skip.add(b)
        queue += [o for o in g.objects(b) if isinstance(o, rdflib.BNode) and o not in skip]
    for s, p, o in list(g):
        if s in skip or o in skip:
            g.remove((s, p, o))
    return g.serialize(format="nt"), kinds


def triple(s, p, o):
    return f"<{s}> <{p}> <{o}> .\n"


def examine(name, *args):
    try:
        return examined(name, *args)
    except subprocess.TimeoutExpired:
        return {"name": name, "problem": "the reasoner did not finish in ten minutes"}
    except RuntimeError as e:
        return {"name": name, "problem": "the reasoner rejects it (" + " ".join(str(e).split())[:200] + ")"}


def examined(name, host, term, mapping, module, kinds, further=None):
    """Everything about one ontology. host is its text in N-Triples."""
    lines = sorted(mapping, key=str)
    mapped = {n: next((b if a == c else a for a, p, b in lines if c in (a, b)), None) for n, c in NOTIONS.items()}
    probes = ""
    for theory, (kind, _) in kinds.items():
        probes += triple(PROBE + theory, RDFS.subClassOf, term) + triple(PROBE + theory, RDFS.subClassOf, kind)
    for i, (n, c) in enumerate(NOTIONS.items()):
        if mapped[n]:
            probes += triple(f"{PROBE}new{i}", OWL.disjointWith, mapped[n])
            probes += triple(f"{PROBE}control{i}", RDFS.subClassOf, f"{PROBE}new{i}") + triple(f"{PROBE}control{i}", RDFS.subClassOf, c)

    def run(bridge, *more):
        return unsatisfiable(host + module + probes + "".join(triple(*t) for t in bridge) + "".join(more), timeout=600)
    alone = unsatisfiable(host, timeout=600)
    if alone is None or term in alone:
        return {"name": name, "problem": "inconsistent on its own, or its term for desire is unsatisfiable"}
    assumption = triple(*ASSUMPTION)
    found = {"ontology": run(lines), "assumption": run(lines, assumption)}
    if None in found.values() or any(term in f or any(str(k) in f for k, _ in kinds.values()) for f in found.values()):
        return {"name": name, "problem": "after the merge, something that has to be possible is not"}
    result = {"name": name, "answers": {}, "needs": {}, "mapped": mapped}
    for i, n in enumerate(NOTIONS):
        members = [t for t, (_, uses) in kinds.items() if uses == n]
        by = {k: [t in f for t in members] for k, f in found.items()}
        assert all(len(set(v)) == 1 for v in by.values()), f"{name}: theories with the notion '{n}' disagree"
        if not mapped[n] or f"control{i}" not in found["ontology"]:
            result["answers"][n] = "not testable"
        elif by["ontology"][0]:
            result["answers"][n] = "excluded"
        elif by["assumption"][0]:
            result["answers"][n] = "excluded with the assumption"
        else:
            result["answers"][n] = "not excluded"
        if result["answers"][n].startswith("excluded"):
            more = () if by["ontology"][0] else (assumption,)
            result["needs"][n] = [t for t in lines if members[0] not in run([x for x in lines if x != t], *more)]
    if further:
        with_it = run(lines, further)
        result["further"] = None if with_it is None or term in with_it else sorted({kinds[t][1] for t in kinds if t in with_it and t not in found["ontology"]})
    return result


def bridge(text_or_path):
    g = rdflib.Graph()
    g.parse(data=text_or_path, format="turtle") if text_or_path.startswith("@prefix x:") else g.parse(text_or_path, format="turtle")
    return [t for t in g if t[1] in (OWL.equivalentClass, RDFS.subClassOf)]


def text(path):
    return merge([os.path.join(ROOT, path)]).serialize(format="nt")


def module_of(robot, source, term, mapping):
    """The axioms on classes and properties of a large ontology that bear on these terms."""
    out = os.path.join(ROOT, "benchmark", "sources", "cosmo-module.owl")
    terms = {term} | {str(x) for t in mapping for x in (t[0], t[2]) if not str(x).startswith(str(O))}
    subprocess.run(["java", "-Xmx3000M", "-jar", robot, "extract", "--method", "BOT", "--individuals", "exclude", "--input", os.path.join(ROOT, source),
                    *[a for t in sorted(terms) for a in ("--term", t)], "--output", out], check=True)
    return "benchmark/sources/cosmo-module.owl"


def short(iri):
    return str(iri).split("/")[-1].split("#")[-1].replace("_", ":")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--try", dest="trial", action="store_true")
    ap.add_argument("--robot")
    a = ap.parse_args()
    module, kinds = ours()
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = []
        if a.trial:
            for name, classes, mapping, expected in INVENTED:
                g = rdflib.Graph().parse(data=classes, format="turtle")
                jobs.append((expected, pool.submit(examine, name, g.serialize(format="nt"), "https://example.org/invented#Wanting", bridge(mapping), module, kinds)))
        chosen = ONTOLOGIES[-1:] if a.trial else ONTOLOGIES
        for name, source, term, mapping, further in chosen:
            m = bridge(os.path.join(ROOT, "benchmark", "bridges", mapping))
            if "cosmo" in source:
                source = module_of(a.robot, source, term, m)
            extra = text(further) if further else None
            jobs.append((["not testable", "not testable", "excluded"] if a.trial else None, pool.submit(examine, name, text(source), term, m, module, kinds, extra)))
        done = [(expected, job.result()) for expected, job in jobs]
    ok = True
    if a.trial:
        for expected, r in done:
            got = list(r["answers"].values()) if "answers" in r else [r["problem"]]
            ok &= got == expected
            print(f"[{'PASS' if got == expected else 'FAIL'}] {r['name']}: " + "; ".join(f"{n}: {x}" for n, x in zip(NOTIONS, got)))
        return 0 if ok else 1
    write([r for _, r in done], kinds)
    return 0


def write(results, kinds):
    robot_free = [r for r in results if "answers" in r]
    lines = ["# What ontologies rule out about desire: results", "",
             f"Run on {datetime.date.today()} with Owlready2 {owlready2.VERSION} and the HermiT that comes with it. The question, the",
             "mapping and the meaning of the answers are in [PROTOCOL.md](PROTOCOL.md).", "",
             "| Ontology and term | " + " | ".join(f"Can it be {n}?" for n in NOTIONS) + " |", "|---|" + "---|" * len(NOTIONS)]
    for r in results:
        lines.append(f"| {r['name']} | " + (" | ".join(r["answers"].values()) if "answers" in r else f"no result: {r['problem']} | |") + " |")
    lines += ["", "Theories that use each notion:", ""]
    lines += [f"- {n}: " + ", ".join(sorted(t for t, (_, uses) in kinds.items() if uses == n)) for n in NOTIONS]
    cells = [x for r in robot_free for x in r["answers"].values()]
    lines += ["", f"{sum(x != 'not testable' for x in cells)} of {len(cells)} cells are testable. " +
              "; ".join(f"{cells.count(x)} {x}" for x in ("excluded", "excluded with the assumption", "not excluded")) + ".", "",
              "## Lines of the mapping that each exclusion needs", "", "| Ontology and term | Notion | Lines |", "|---|---|---|"]
    for r in robot_free:
        for n, needed in r["needs"].items():
            lines.append(f"| {r['name']} | {n} | " + "; ".join(f"{short(s)} {'=' if p == OWL.equivalentClass else 'under'} {short(o)}" for s, p, o in needed) + " |")
    for r in robot_free:
        if "further" in r:
            lines += ["", f"{r['name']}, with the further assumption of the protocol, also excludes: " + (", ".join(r["further"] or []) or "nothing more") + "."]
    out = os.path.join(ROOT, "benchmark", "RESULTS.md")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
