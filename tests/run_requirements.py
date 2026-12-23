#!/usr/bin/env python3
"""Tests of the requirements of OntoDesire 0.4.0 (requirements/ORSD.md).

One test for each requirement. A functional test compares the answer with one
that is known from a source outside OntoDesire. run_tests.py is a separate suite,
about the axioms and the shapes.

    python3 tests/run_requirements.py              tests this directory
    python3 tests/run_requirements.py --release D  tests a release unpacked in D

A release from before 0.4.0 is judged by its own query where it has one. Where it
has none, the query of this directory is run on its data and reported apart.

The tests of NFR1 and CQ6 on published ontologies need the files that
audit/retrieve-sources.sh downloads. Without them those parts are skipped, and the
report says so. A full OWL 2 DL profile check needs ROBOT (--robot robot.jar).

Requires: rdflib, owlready2 (bundles HermiT; needs Java).
"""
import argparse
import csv
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from itertools import combinations

import rdflib
from rdflib import URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS, XSD

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "tests"))
from axioms import axioms, desire_axioms  # noqa: E402
from reasoning import both, classify, merge, probe, unsatisfiable, without  # noqa: E402

O = rdflib.Namespace("https://w3id.org/ontodesire#")
BDI = rdflib.Namespace("https://w3id.org/fossr/ontology/bdi/")
CORE, COMMITMENTS, THEORIES, AUDIT = ("ontodesire-core.ttl", "ontodesire-commitments.ttl",
                                      "ontodesire-theories.ttl", "commitments-audit.ttl")
OWN_QUERIES = {"CQ1": "CQ-M4_audited_commitments", "CQ2": "CQ-M4_audited_commitments", "CQ3": "CQ-M5_self_declared",
               "CQ7": "CQ-M1_marks_per_theory", "CQ8": "CQ-M3_categories", "CQ9": "CQ-M2_objections",
               "CQ10": "CQ-D1_nora_partitions", "CQ11": "CQ-D1_nora_partitions", "CQ12": "CQ-D1_nora_partitions"}
NEW_QUERIES = {"CQ1": "CQ01_positions", "CQ2": "CQ02_open_axes", "CQ3": "CQ03_own_positions", "CQ4": "CQ04_compare_terms",
               "CQ7": "CQ07_constitutive_marks", "CQ8": "CQ08_desire_under_theory", "CQ9": "CQ09_objections",
               "CQ10": "CQ10_bearer_and_content", "CQ11": "CQ11_standing_or_occurrent", "CQ12": "CQ12_own_sake_or_means"}
TITLES = {
    "NFR1": "importing the declarations changes nothing in the host", "NFR2": "each theory is consistent with the core",
    "NFR3": "positions name their evidence, theories their source", "NFR4": "no theory is imposed",
    "NFR5": "identifiers persist", "CQ1": "position of a term, with the evidence", "CQ2": "open axes, and who left them open",
    "CQ3": "positions of OntoDesire itself", "CQ4": "comparison of two terms", "CQ5": "positions that cannot both hold",
    "CQ6": "theories that an ontology rules out", "CQ7": "constitutive aspects, and theories that share them",
    "CQ8": "what a desire is under a theory, and its class", "CQ9": "objections and answers",
    "CQ10": "whose the desire is, and what it is about", "CQ11": "standing or occurrent", "CQ12": "for its own sake or as a means"}


class Fail(Exception):
    pass


def need(condition, why):
    if not condition:
        raise Fail(why)


def path(root, *p):
    return os.path.join(root, *p)


def graph(root, *files):
    missing = [f for f in files if not os.path.exists(path(root, f))]
    need(not missing, "no " + ", ".join(missing))
    return merge([path(root, f) for f in files])


def rows(root, name, *files, queries=None):
    q = path(queries or root, "queries", name + ".rq")
    need(os.path.exists(q), f"no query {name}")
    with open(q, encoding="utf-8") as fh:
        return [["" if v is None else str(v) for v in r] for r in graph(root, *files).query(fh.read())]


def local(iri):
    return str(iri).replace("#", "/").rstrip("/").split("/")[-1]


# --- Known answers -----------------------------------------------------------------
# Each function receives the rows of a query and fails unless the known answer is
# among them. The source of the answer is in the comment and in requirements/ORSD.md.

def cq1(r):
    # BDI Ontology: Desire rdfs:subClassOf MentalState; MentalProcess owl:disjointWith MentalState.
    mine = [x for x in r if x[0] == str(BDI.Desire)]
    need(mine, "the desire of the BDI Ontology is not there")
    text = " | ".join(" ".join(x[1:4]) for x in mine if "categor" in x[1])
    need("as opposed to a process" in text, f"BDI Desire, category: expected a state as opposed to a process, got '{text}'")


def cq2(r):
    # Toyoshima et al. (2020, p. 148): "we remain neutral on the object of desire".
    hit = [x for x in r if "Toyoshima" in x[0] and "content" in " ".join(x[1:]).lower()]
    need(any("say so" in " ".join(x) or "DELIBERATELY" in " ".join(x) for x in hit),
         "Toyoshima et al. leave the content open and say so; no such row")


def cq3(r):
    need(any("some content" in " ".join(x) or "at least one content" in " ".join(x) for x in r),
         "that a desire has some content is an axiom of the core and is not declared")


def cq4(r):
    # Emotion Ontology: feeling of desire < ... < mental process < ... < process. BDI Ontology: as in CQ1.
    # They differ. That one excludes the other needs an assumption, so it must not be stated without it.
    hit = [x for x in r if {local(x[0]), local(x[1])} == {"MFOEM_000220", "Desire"} and x[2] == "category"]
    need(hit and hit[0][3] == "different", "MFOEM feeling of desire and BDI Desire: expected 'different' on category")
    need(len(hit[0]) < 7 or hit[0][6] in ("", "the second rules out the first"), f"unexpected exclusion: {hit[0][6:]}")


def cq7(r):
    # Schroeder (2015, 1.1): both are dispositions to act; the second depends on what the agent believes.
    a = [x[1:] for x in r if x[0].startswith("simple action")]
    b = [x[1:] for x in r if x[0].startswith("sophisticated action")]
    need(a and b, "the two dispositional theories of action are not there")
    need({x[0] for x in a} & {x[0] for x in b}, "they share no aspect")
    need([x[:2] for x in a] != [x[:2] for x in b], "nothing tells the simple theory from the sophisticated one")


def cq9(r):
    # Schroeder (2015, 1.1): the objection of the double fault.
    def says(relation, theory):
        return any("double fault" in x[0] and x[1] == relation and theory in x[2] for x in r)
    need(says("suffered by", "sophisticated action") and says("answered by", "teleofunctional"),
         "the double fault objection should bear on the sophisticated theory and be answered by the teleofunctional one")


def cq10(r):
    # Schroeder (2015, 2.1): Nora's desire for tea, that she drink a cup of tea in the near future.
    need(any("tea" in x[0] and "Nora" == x[1] and "drinks a cup of tea" in x[2] for x in r if len(x) > 2),
         "Nora's desire for tea: neither her nor what she desires is given")


def cq11(r):
    # Schroeder (2015, 2.4): she has a standing desire to try new kinds of tea.
    need(any("new teas" in x[0] and "standing" in x[1] for x in r), "Nora's desire to try new teas: expected 'standing'")


def cq12(r):
    # Schroeder (2015, 2.2): "my father desires my welfare both intrinsically and instrumentally".
    w = {x[1] for x in r if "father" in x[0].lower()}
    need({"for its own sake", "as a means"} <= w, "a father's desire for his child's welfare: expected both")


ANSWERS = {"CQ1": (cq1, AUDIT, COMMITMENTS), "CQ2": (cq2, AUDIT, COMMITMENTS), "CQ3": (cq3, CORE, COMMITMENTS),
           "CQ4": (cq4, AUDIT, COMMITMENTS), "CQ7": (cq7, CORE, COMMITMENTS), "CQ9": (cq9, CORE, COMMITMENTS),
           "CQ10": (cq10, CORE, COMMITMENTS), "CQ11": (cq11, CORE, COMMITMENTS), "CQ12": (cq12, CORE, COMMITMENTS)}


# --- Checks that go beyond one row ---------------------------------------------------

def one_outcome_per_axis(root):
    """Every term audited in full has exactly one outcome on each of the three axes."""
    g = graph(root, AUDIT, COMMITMENTS)
    axes = {O.FamilyAxis: O.commitsToFamily, O.ContentStanceAxis: O.commitsToContentStance,
            O.CategorialStanceAxis: O.commitsToCategorialStance}
    bad = []
    for t in sorted({s for p in axes.values() for s in g.subjects(p, None)}):
        for a, p in axes.items():
            n = len(set(g.objects(t, p))) + sum((t, q, a) in g for q in (O.noAttributableCommitmentOn, O.deliberatelyUncommittedOn))
            if n != 1:
                bad.append(f"{local(t)}: {n} on {local(a)}")
    need(not bad, "not exactly one outcome per axis: " + "; ".join(bad))


def axioms_accounted_for(root):
    """audit/core-axioms.tsv lists the axioms on desire. What it calls declared is
    declared, and every declaration names axioms that are in the files."""
    f = path(root, "audit", "core-axioms.tsv")
    need(os.path.exists(f), "no audit/core-axioms.tsv")
    with open(f, encoding="utf-8") as fh:
        listed = list(csv.DictReader((x for x in fh if not x.startswith("#")), delimiter="\t"))
    actual, names = desire_axioms(root), {x["axiom"] for x in listed}
    need(not actual - names, "axioms not examined: " + "; ".join(sorted(actual - names)[:4]))
    need(not names - actual, "listed, but not in the core: " + "; ".join(sorted(names - actual)[:4]))
    need(all(x["reason"].strip() for x in listed), "an axiom has no reason")
    g = graph(root, CORE, COMMITMENTS, THEORIES)
    every, cited = axioms(g), {}
    for a in g.subjects(OWL.annotatedProperty, O.commitsToStructuralStance):
        need((g.value(a, OWL.annotatedSource), O.commitsToStructuralStance, g.value(a, OWL.annotatedTarget)) in g, "evidence for a position that nobody takes")
        position = local(g.value(a, OWL.annotatedTarget))
        for part in str(g.value(a, O.commitmentEvidence)).split("; "):
            quote = re.match(r"skos:definition of (\w+): '(.*)'$", part)
            real = quote.group(2) in str(g.value(O[quote.group(1)], SKOS.definition)) if quote else part in every
            need(real, f"{position}: not in the files: {part}")
            cited.setdefault(position, set()).add(part)
    bare = {local(t) for t in g.objects(None, O.commitsToStructuralStance)} - set(cited)
    need(not bare, "positions that name no axiom: " + ", ".join(sorted(bare)))
    wrong = [x["axiom"] for x in listed if x["status"] == "declared" and x["axiom"] not in cited.get(x["position"], ())]
    need(not wrong, "called declared, but the declaration does not name the axiom: " + "; ".join(wrong))
    return f"{len(listed)} axioms examined, {len(cited)} positions declared"


def theories_of(g):
    kinds = {O.TheoryOfDesire, O.MonofactorialTheory, O.HolisticTheory}
    return sorted({s for k in kinds for s in g.subjects(RDF.type, k)})


def readings(root):
    g = graph(root, CORE, COMMITMENTS, THEORIES)
    r = {t: list(g.objects(t, O.readingClass)) for t in theories_of(g)}
    bad = [local(t) for t, c in r.items() if len(c) != 1]
    need(not bad, "not exactly one class for: " + ", ".join(bad))
    return g, {t: c[0] for t, c in r.items()}


def module_probes(root):
    """One run of the reasoner answers NFR2, NFR4, CQ5 and CQ8. Returns the unsatisfiable probes."""
    try:
        g, r = readings(root)
    except Fail as e:
        return str(e)
    names = list(r)
    for t in names:
        probe(g, "holds-" + local(t), r[t])
        probe(g, "fails-" + local(t), O.Desire, without(g, r[t]))
    for a, b in combinations(names, 2):
        probe(g, f"both-{local(a)}-{local(b)}", r[a], r[b])
    probe(g, "pleasure-not-disposition", r.get(O.HedonicDispositional, OWL.Thing), without(g, O.Disposition))
    probe(g, "good-not-belief", r.get(O.DesireAsBeliefInGood, OWL.Thing), without(g, O.Belief))
    return unsatisfiable(g) or {"INCONSISTENT"}


def theses(root, pool, extra=()):
    """What becomes impossible in the core if every desire is what a theory says?
    {theory: a call that gives the answer}, one run of the reasoner for each theory."""
    try:
        g, r = readings(root)
    except Fail:
        return {}
    for t in extra:
        g.add(t)
    text = g.serialize(format="nt")
    core = {str(c) for c in rdflib.Graph().parse(path(root, CORE), format="turtle").subjects(RDF.type, OWL.Class)}

    def lost(reading):
        found = unsatisfiable(text + f"<{O.Desire}> <{RDFS.subClassOf}> <{reading}> .\n")
        return "everything: inconsistent" if found is None else ", ".join(sorted(local(c) for c in found & core))
    return {local(t): pool.submit(lost, c) for t, c in r.items()}


def bdi_exclusions(root, source, assume):
    """Which theories does the BDI Ontology rule out, with and without the further assumption?"""
    try:
        _, r = readings(root)
    except Fail as e:
        return str(e)
    files = [path(root, f) for f in (CORE, COMMITMENTS, THEORIES)] + [source, path(HERE, "audit", "bridges", "fossr-bdi.ttl")]
    if assume:
        files.append(path(HERE, "audit", "bridges", "fossr-bdi-assumption.ttl"))
    g = merge(files)
    for t, c in r.items():
        probe(g, local(t), BDI.Desire, c)
    probe(g, "its-mental-process", BDI.Desire, BDI.MentalProcess)
    probe(g, "any", BDI.Desire)
    return unsatisfiable(g) or {"INCONSISTENT"}


def host_view(paths):
    """Subsumptions between the terms of a host, and its unsatisfiable classes."""
    r = classify(merge(paths))
    if r is None:
        return None
    own = lambda i: i.startswith("https://w3id.org/ontodesire")
    return {(c, a) for c, up in r[1].items() if not own(c) for a in up if not own(a)}, {u for u in r[0] if not own(u)}


def host_change(alone, merged):
    return "inconsistent" if None in (alone, merged) else (len(alone[0]), len(alone[0] ^ merged[0]) + len(alone[1] ^ merged[1]))


def undeclared(root):
    g = rdflib.Graph().parse(path(root, COMMITMENTS), format="turtle")
    kinds = {OWL.AnnotationProperty, OWL.ObjectProperty, OWL.DatatypeProperty}
    builtin = tuple(str(n) for n in (RDF, RDFS, OWL, XSD))
    return sorted({local(p) for p in g.predicates() if not str(p).startswith(builtin) and not kinds & set(g.objects(p, RDF.type))})


def evidence_and_sources(root):
    g = graph(root, CORE, COMMITMENTS, AUDIT)
    no_source = [local(t) for t in theories_of(g) if g.value(t, DCTERMS.source) is None]
    need(not no_source, f"{len(no_source)} theories without a source")
    props = (O.commitsToFamily, O.commitsToContentStance, O.commitsToCategorialStance, O.commitsToStructuralStance,
             O.rulesOut, O.noAttributableCommitmentOn, O.deliberatelyUncommittedOn)
    annotated = {(g.value(a, OWL.annotatedSource), g.value(a, OWL.annotatedTarget)) for a in g.subjects(RDF.type, OWL.Axiom)
                 if g.value(a, O.commitmentEvidence) is not None}
    bare = [f"{local(s)} {local(p)}" for p in props for s, t in g.subject_objects(p)
            if g.value(s, O.commitmentEvidence) is None and (s, t) not in annotated]
    need(not bare, "positions without evidence: " + "; ".join(bare))


def identifiers(root):
    files = [f for f in (CORE, COMMITMENTS, THEORIES, AUDIT) if os.path.exists(path(root, f))]
    g = graph(root, *files)
    with open(path(HERE, "tests", "terms-0.3.0.txt"), encoding="utf-8") as fh:
        old = [x.strip() for x in fh if x.strip() and not x.startswith("#")]
    gone = [t for t in old if (O[t], None, None) not in g]
    need(not gone, "terms of 0.3.0 that disappeared: " + ", ".join(gone))
    lost = [local(s) for s in g.subjects(OWL.deprecated, None)
            if not any((r, None, None) in g for r in g.objects(s, DCTERMS.isReplacedBy))]
    need(not lost, "deprecated without a replacement: " + ", ".join(lost))
    # w3id.org sends the core, commitments and audit IRIs to the front page and to their
    # Turtle files, and every other path to the same path in docs/.
    base, routed = "https://w3id.org/ontodesire", {"", "/commitments", "/audit"}
    iris = {base + "/0.3.0", base + "/commitments/0.3.0"}
    for o in g.subjects(RDF.type, OWL.Ontology):
        iris |= {str(i) for i in (o, *g.objects(o, OWL.versionIRI), *g.objects(o, OWL.priorVersion))}
    pages = [i for i in sorted(iris) if i[len(base):] not in routed and not os.path.exists(path(root, "docs", *i[len(base) + 1:].split("/"), "index.html"))]
    need(not pages, "no page for " + ", ".join(p[len(base):] for p in pages))
    old = [f for f in files if not os.path.exists(path(root, "docs", f)) or open(path(root, "docs", f), encoding="utf-8").read() != open(path(root, f), encoding="utf-8").read()]
    need(not old, "the published copy is not the same as " + ", ".join(old))


def profile_violations(robot, *files):
    """Lines that ROBOT reports against OWL 2 DL for these files, merged."""
    with tempfile.TemporaryDirectory() as td:
        out = path(td, "report.txt")
        inputs = [x for f in files for x in ("--input", f)]
        subprocess.run(["java", "-Xmx1500M", "-jar", robot, "merge", *inputs, "validate-profile", "--profile", "DL", "--output", out], capture_output=True, text=True)
        need(os.path.exists(out), "ROBOT wrote no report for " + ", ".join(map(os.path.basename, files)))
        with open(out, encoding="utf-8", errors="replace") as fh:
            return sum(1 for x in fh if x.strip()) - 1  # the first line is a heading


# --- Runner ----------------------------------------------------------------------------

def run(root, robot):
    own = os.path.exists(path(root, "queries", "CQ-M1_marks_per_theory.rq")) and root != HERE
    src = lambda f: path(HERE, "audit", "sources", f)
    hosts = [(n, src(f)) for n, f in (("BDI Ontology", "fossr-bdi.ttl"), ("MF", "MF.owl"), ("MFOEM", "MFOEM.owl")) if os.path.exists(src(f))]
    results, notes = {}, []
    # Processes for the three published ontologies, threads for the short runs of HermiT.
    with ProcessPoolExecutor(max_workers=3) as big, ThreadPoolExecutor(max_workers=4) as small:
        views = {n: [big.submit(host_view, p) for p in ([f], [f, path(root, COMMITMENTS)])] for n, f in reversed(hosts)}
        probes = small.submit(module_probes, root)
        effects = theses(root, small)
        bdi = {a: small.submit(bdi_exclusions, root, src("fossr-bdi.ttl"), a) for a in (False, True)} if os.path.exists(src("fossr-bdi.ttl")) else {}
        probes = probes.result()
        effects = {t: f.result() for t, f in effects.items()}
        change = {n: host_change(*(f.result() for f in views[n])) for n, _ in hosts}
        bdi = {a: f.result() for a, f in bdi.items()}
        checked = {n: [small.submit(profile_violations, robot, *p) for p in ([f], [f, path(root, COMMITMENTS)])] for n, f in hosts} if robot else {}
        alone = small.submit(profile_violations, robot, path(root, COMMITMENTS)) if robot else None

    def test(key, f):
        try:
            results[key] = ("PASS", f() or "")
        except Fail as e:
            results[key] = ("FAIL", str(e))

    def nfr1():
        u = undeclared(root)
        need(not u, "outside OWL 2 DL: used and not declared: " + ", ".join(u))
        outside = [n for n, (before, after) in checked.items() if after.result() > before.result()]
        need(not outside, "importing the module adds violations of OWL 2 DL to " + ", ".join(outside))
        need(not alone or alone.result() <= 0, "the module is outside OWL 2 DL")
        bad = [n for n, c in change.items() if c == "inconsistent" or c[1]]
        need(not bad, "entailments change in: " + ", ".join(bad))
        return "; ".join(f"{n}: {c[0]} subsumptions, none changed" for n, c in change.items()) + ("; OWL 2 DL: no violation added to any (ROBOT)" if robot else "; full profile check not run (needs --robot)")

    def from_probes(f):
        need(not isinstance(probes, str), probes)
        need("INCONSISTENT" not in probes, "core and module are inconsistent")
        return f()

    def nfr2():
        bad = [p[6:] for p in probes if p.startswith("holds-")]
        need(not bad, "no desire can be what these theories say: " + ", ".join(bad))
        bad = [f"{t} ({lost})" for t, lost in effects.items() if lost]
        need(not bad, "if every desire is what the theory says, the core loses: " + "; ".join(bad))
        return f"{len(effects)} theories, each added as a thesis about every desire"

    def nfr4():
        core = rdflib.Graph().parse(path(root, CORE), format="turtle")
        need((None, OWL.imports, URIRef("https://w3id.org/ontodesire/theories")) not in core, "the core imports the module")
        bad = [p[6:] for p in probes if p.startswith("fails-")]
        need(not bad, "every desire is forced to be what these theories say: " + ", ".join(bad))

    def cq5():
        pairs = sorted(p[5:] for p in probes if p.startswith("both-"))
        joint = lambda a, b: f"{a}-{b}" in pairs or f"{b}-{a}" in pairs
        need(joint("SimpleActionDispositional", "HedonicNeural"), "a disposition to act and an episode of pleasure: expected 'cannot both hold'")
        need(not joint("SimpleActionDispositional", "DesireAsBeliefInGood"), "a disposition to act and a belief in the good: nothing excludes it")
        return f"{len(pairs)} pairs cannot both hold: " + ", ".join(pairs)

    def cq8_classes():
        need({"pleasure-not-disposition", "good-not-belief"} <= probes, "the classes are not a disposition (pleasure) and a belief (good)")

    def cq6():
        if not bdi:
            return "SKIPPED: run audit/retrieve-sources.sh first"
        for v in bdi.values():
            need(not isinstance(v, str), v)
            need("any" not in v and "INCONSISTENT" not in v, "the bridge makes the BDI Ontology incoherent")
        plain = {x for x in bdi[False] if "://" not in x}
        need({"DesireAsBeliefInGood", "its-mental-process"} <= plain, "expected: rules out a belief and one of its mental processes")
        g = graph(root, AUDIT, COMMITMENTS)
        derived = {O.DoxasticStateCategory} | ({O.MentalProcessCategory} if "its-mental-process" in plain else set())
        recorded = set(g.objects(BDI.Desire, O.rulesOut))
        need(recorded == derived, "recorded in the audit: " + (", ".join(sorted(map(local, recorded))) or "nothing") + "; derived: " + ", ".join(sorted(map(local, derived))))
        more = sorted({x for x in bdi[True] if "://" not in x} - plain)
        return "without the assumption: " + ", ".join(sorted(plain - {"its-mental-process"})) + "; with it, also: " + (", ".join(more) or "none")

    test("NFR1", nfr1)
    test("NFR2", lambda: from_probes(nfr2))
    test("NFR3", lambda: evidence_and_sources(root))
    test("NFR4", lambda: from_probes(nfr4))
    test("NFR5", lambda: identifiers(root))
    test("CQ5", lambda: from_probes(cq5))
    test("CQ6", cq6)

    def functional(key, queries, name):
        check, *files = ANSWERS[key]
        check(rows(root, name, *files, queries=queries))
        if key == "CQ1" and not own:
            one_outcome_per_axis(root)
        if key == "CQ3" and not own:
            return axioms_accounted_for(root)

    for key in ANSWERS:
        name = OWN_QUERIES.get(key) if own else NEW_QUERIES[key]
        if name:
            test(key, lambda: functional(key, root, name))
        else:
            results[key] = ("FAIL", "no query for this question")
        if own and results[key][0] == "FAIL":
            try:
                functional(key, HERE, NEW_QUERIES[key])
                notes.append(f"{key}: with the query of 0.4.0 its data give the known answer")
            except Fail:
                pass
    if own:
        test("CQ8", lambda: need(any("#" in c for r in rows(root, OWN_QUERIES["CQ8"], CORE, COMMITMENTS) for c in r), "gives the kind of thing, not a class"))
    else:
        def cq8():
            r = rows(root, NEW_QUERIES["CQ8"], CORE, COMMITMENTS, THEORIES)
            need(r and all(x[2] and x[3] for x in r), "a theory has no class or no definition")
            from_probes(cq8_classes)
            return f"{len(r)} theories, one class each"
        test("CQ8", cq8)
    return results, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--release", default=HERE)
    ap.add_argument("--name", help="name of the release, for the report")
    ap.add_argument("--robot")
    ap.add_argument("--output")
    a = ap.parse_args()
    root = os.path.abspath(a.release)
    results, notes = run(root, a.robot)
    order = [k for k in TITLES]
    passed = sum(results[k][0] == "PASS" for k in order)
    out = [f"# Requirements of OntoDesire 0.4.0, tested on {a.name or 'this directory'}"]
    out += [f"[{results[k][0]}] {k} {TITLES[k]}" + (f": {results[k][1]}" if results[k][1] else "") for k in order]
    out += [f"{passed} of {len(order)} pass"] + (["", "Queries that the release does not have:"] + notes if notes else [])
    text = "\n".join(out) + "\n"
    print(text)
    with open(a.output or path(HERE, "tests", "REQUIREMENTS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0 if passed == len(order) else 1


if __name__ == "__main__":
    sys.exit(main())
