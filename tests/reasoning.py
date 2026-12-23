"""Small helpers around HermiT (through Owlready2). Nothing is read from the
network: the imports are merged from local files and then removed."""
import os
import tempfile

import owlready2
import rdflib
from rdflib import BNode, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS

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


def unsatisfiable(g):
    r = classify(g)
    return None if r is None else {u[len(PROBE):] if u.startswith(PROBE) else u for u in r[0]}
