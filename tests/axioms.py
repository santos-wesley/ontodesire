"""Lists the axioms of the core that reach odsr:Desire (criterion C4, part i):
those that mention it, one of its superclasses or subclasses, or a property that
has one of them in its domain or range, plus the axioms on belief and besire.

    python3 tests/axioms.py [directory]     prints the list
"""
import os
import sys

import rdflib
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS

ODSR = rdflib.Namespace("https://w3id.org/ontodesire#")
PREFIXES = ((str(ODSR), ""), (str(OWL), "owl:"), (str(RDFS), "rdfs:"),
            ("http://www.w3.org/2001/XMLSchema#", "xsd:"), ("http://xmlns.com/foaf/0.1/", "foaf:"))
RESTRICTIONS = (OWL.someValuesFrom, OWL.allValuesFrom, OWL.hasValue, OWL.cardinality, OWL.minCardinality,
                OWL.maxCardinality, OWL.qualifiedCardinality, OWL.minQualifiedCardinality,
                OWL.maxQualifiedCardinality)


def name(g, x):
    if isinstance(x, rdflib.BNode):
        for p in (OWL.unionOf, OWL.intersectionOf, OWL.members):
            items = g.value(x, p)
            if items is not None:
                return name(g, p) + "(" + ", ".join(name(g, i) for i in Collection(g, items)) + ")"
        on = g.value(x, OWL.onProperty)
        for p in RESTRICTIONS:
            v = g.value(x, p)
            if on is not None and v is not None:
                c = g.value(x, OWL.onClass)
                return f"[{name(g, on)} {name(g, p)} {name(g, v)}{' ' + name(g, c) if c is not None else ''}]"
        c = g.value(x, OWL.complementOf)
        return f"not({name(g, c)})" if c is not None else "[?]"
    if isinstance(x, rdflib.Literal):
        return str(x)
    for p, q in PREFIXES:
        if str(x).startswith(p):
            return q + str(x)[len(p):]
    return str(x)


def axioms(g, only=None):
    """The class and property axioms of a graph, as text. With a set of classes, only
    the axioms that mention one of them, or a property that has one of them in its
    domain or range."""
    found = set()
    classes = only if only is not None else {c for c in g.subjects(RDF.type, OWL.Class) if isinstance(c, rdflib.URIRef)}
    for c in classes:
        for p in (RDFS.subClassOf, OWL.equivalentClass, OWL.disjointWith):
            for o in g.objects(c, p):
                found.add(f"{name(g, c)} {name(g, p)} {name(g, o)}")
    for b in g.subjects(RDF.type, OWL.AllDisjointClasses):
        members = list(Collection(g, g.value(b, OWL.members)))
        if classes & set(members):
            found.add("disjoint(" + ", ".join(sorted(name(g, m) for m in members)) + ")")
    for t in (OWL.ObjectProperty, OWL.DatatypeProperty):
        for p in g.subjects(RDF.type, t):
            ends = {RDFS.domain: g.value(p, RDFS.domain), RDFS.range: g.value(p, RDFS.range)}
            if only is None or only & set(ends.values()):
                for q, v in ends.items():
                    if v is not None:
                        found.add(f"{name(g, p)} {name(g, q)} {name(g, v)}")
                for k in g.objects(p, RDF.type):
                    if k != t:
                        found.add(f"{name(g, p)} rdf:type {name(g, k)}")
    return found


def desire_axioms(root):
    g = rdflib.Graph()
    for f in ("ontodesire-core.ttl", "ontodesire-commitments.ttl"):
        g.parse(os.path.join(root, f), format="turtle")
    desire = ODSR.Desire
    above, stack = [], [desire]
    while stack:
        for s in g.objects(stack.pop(), RDFS.subClassOf):
            if isinstance(s, rdflib.URIRef) and s not in above:
                above.append(s)
                stack.append(s)
    below = [s for s in g.transitive_subjects(RDFS.subClassOf, desire) if s != desire]
    related = {desire, *above, *below}
    return axioms(g, related) | {a for a in axioms(g, {ODSR.Belief, ODSR.Besire})
                                 if a.startswith(("Belief ", "Besire "))}


if __name__ == "__main__":
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print("\n".join(sorted(desire_axioms(sys.argv[1] if len(sys.argv) > 1 else here))))
