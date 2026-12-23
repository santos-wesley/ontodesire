"""Small helpers around HermiT, which comes with Owlready2. Nothing is read from
the network: the imports are merged from local files and then removed."""
import os
import subprocess
import tempfile

import owlready2
import rdflib
from rdflib import BNode, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS
from owlready2 import reasoning as owlready2_reasoning

PROBE = "https://example.org/probe#"


def merge(paths, extra=()):
    g = rdflib.Graph()
    for p in paths:
        g.parse(p, format="xml" if p.endswith(".owl") else "turtle")
    for t in extra:
        g.add(t)
    g.remove((None, OWL.imports, None))
    return g


def both(g, *classes):
    b, items = BNode(), BNode()
    Collection(g, items, list(classes))
    g.add((b, RDF.type, OWL.Class))
    g.add((b, OWL.intersectionOf, items))
    return b


def without(g, c):
    b = BNode()
    g.add((b, RDF.type, OWL.Class))
    g.add((b, OWL.complementOf, c))
    return b


def probe(g, key, *classes):
    """A class whose members would have to belong to all the given classes. If it
    is unsatisfiable, nothing can."""
    p = URIRef(PROBE + key)
    g.add((p, RDF.type, OWL.Class))
    g.add((p, RDFS.subClassOf, both(g, *classes)))


def classify(g):
    """(unsatisfiable class IRIs, {class: ancestors}), or None if inconsistent."""
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, "merged.owl")
        g.serialize(destination=path, format="xml")
        world = owlready2.World()
        onto = world.get_ontology("file://" + path.replace(os.sep, "/")).load()
        try:
            with onto:
                owlready2.sync_reasoner_hermit(world, debug=0, infer_property_values=False)
        except owlready2.base.OwlReadyInconsistentOntologyError:
            return None
        unsat = {c.iri for c in world.inconsistent_classes()}
        return unsat, {c.iri: {a.iri for a in c.ancestors() if hasattr(a, "iri")} for c in world.classes()}


def unsatisfiable(g, timeout=None):
    """Unsatisfiable classes, probes by their key and others by their IRI, or None if
    the ontology is inconsistent. Takes a graph, or its text in N-Triples. Calls HermiT
    directly, which takes about a second."""
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, "merged.nt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(g if isinstance(g, str) else g.serialize(format="nt"))
        # The two options make many short runs at a time much faster.
        run = subprocess.run([owlready2.JAVA_EXE, "-Xmx1000M", "-XX:+UseSerialGC", "-XX:TieredStopAtLevel=1",
                              "-cp", owlready2_reasoning._HERMIT_CLASSPATH,
                              "org.semanticweb.HermiT.cli.CommandLine", "-U", "file:///" + path.replace(os.sep, "/")],
                             capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    if "InconsistentOntologyException" in run.stderr:
        return None
    if run.returncode or "equivalent to" not in run.stdout:
        raise RuntimeError("HermiT: " + (run.stderr or run.stdout)[:2000])
    found = {line.strip().strip("<>") for line in run.stdout.splitlines()[1:]} - {"owl:Nothing", str(OWL.Nothing)}
    return {u[len(PROBE):] if u.startswith(PROBE) else u for u in found}
