#!/usr/bin/env python3
"""OntoDesire axiom, shape and vocabulary tests (v0.4.0).

T: the released ontology is consistent, and deliberately ill-formed additions
   are DETECTED, as inconsistencies (HermiT, via Owlready2) or by classification.
   A consistency claim is only informative if the axioms can be violated.
P: each position that OntoDesire declares is the one that its axioms take. What
   the position excludes is excluded, and what is said to stay open is possible.
S: what OWL cannot detect, because of its open-world assumption, is flagged by
   the SHACL shapes (pySHACL).
V: every class and property in use is declared, as OWL 2 DL requires, and has a
   label and a definition. This is one condition of the profile, not a full
   check; for that, run ROBOT's `validate-profile --profile DL` with the imports
   mapped to the local files.

Q: the query that compares two terms gives the right answer on invented terms, for
   every kind of answer it can give.

run_requirements.py is a separate suite, about the requirements.

Usage:  python3 tests/run_tests.py     (from the repository root)
Requires: rdflib, owlready2 (bundles HermiT; needs Java), pyshacl.
Writes tests/RESULTS.txt.
"""
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import owlready2
import rdflib
from pyshacl import validate
from rdflib.collection import Collection
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS, XSD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests"))
from reasoning import PROBE, merge, unsatisfiable  # noqa: E402

OUT = os.path.join(ROOT, "tests", "RESULTS.txt")
ODSR = rdflib.Namespace("https://w3id.org/ontodesire#")
SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")

CORE = ["ontodesire-core.ttl", "ontodesire-commitments.ttl"]
ALL = CORE + ["ontodesire-theories.ttl"]
AUDIT = ["commitments-audit.ttl", "ontodesire-commitments.ttl"]

PREFIXES = """
@prefix odsr: <https://w3id.org/ontodesire#> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix p:    <https://example.org/probe#> .
"""

# --- T. Each block is (name, files, expectation, extra turtle) ---
OWL_TESTS = [
    ("T1 core and commitments module", CORE, "consistent", ""),
    ("T2 the same with the theories module", ALL, "consistent", ""),
    ("T3 monofactorial theory with two distinct marks", CORE, "INCONSISTENT", """
odsr:testRogueMono a odsr:MonofactorialTheory , owl:NamedIndividual ;
    odsr:treatsAsConstitutive odsr:ActionMark , odsr:PleasureMark ."""),
    ("T4 unlabelled theory with three distinct marks", CORE, "INFERRED holistic", """
odsr:testAnonymousTheory a odsr:TheoryOfDesire , owl:NamedIndividual ;
    odsr:treatsAsConstitutive odsr:ActionMark , odsr:PleasureMark , odsr:ReasonsAttention ."""),
    ("T5 the same, written with the deprecated property", CORE, "INFERRED holistic", """
odsr:testAnonymousTheory a odsr:TheoryOfDesire , owl:NamedIndividual ;
    odsr:identifiesDesireWith odsr:ActionMark , odsr:PleasureMark , odsr:ReasonsAttention ."""),
    ("T6 desire with two distinct bearers", CORE, "INCONSISTENT", """
odsr:testBearerA a odsr:Human , owl:NamedIndividual ; owl:differentFrom odsr:testBearerB .
odsr:testBearerB a odsr:Human , owl:NamedIndividual .
odsr:testGreedyDesire a odsr:Desire , owl:NamedIndividual ;
    odsr:hasBearer odsr:testBearerA , odsr:testBearerB ."""),
]


# --- P. (position, what is tried, class expressions that have to hold together, expectation) ---
def r(prop, rest):
    return f"[ a owl:Restriction ; owl:onProperty odsr:{prop} ; {rest} ]"


def no(c):
    return f"[ a owl:Class ; owl:complementOf {c} ]"


def some(prop, c):
    return r(prop, f"owl:someValuesFrom {c}")


def count(prop, bound, k):
    return r(prop, f'owl:{bound}Cardinality "{k}"^^xsd:nonNegativeInteger')


D = "odsr:Desire"
OPEN = None
POSITION_TESTS = [
    ("DesireAsProAttitude", "a desire that is not a mental state", [D, no("odsr:MentalState")], "excluded"),
    ("DesireContentBearerDistinct", "a desire that is a content", [D, "odsr:Content"], "excluded"),
    ("DesireContentBearerDistinct", "a desire that is the one who desires", [D, "odsr:Bearer"], "excluded"),
    ("SomeContent", "a desire about nothing", [D, count("hasContent", "max", 0)], "excluded"),
    ("SingleBearer", "a desire of nobody", [D, count("hasBearer", "max", 0)], "excluded"),
    ("SingleBearer", "a desire of two", [D, count("hasBearer", "min", 2)], "excluded"),
    ("UniversalWorldToMindFit", "a desire without world-to-mind fit", [D, no(r("hasDirectionOfFit", "owl:hasValue odsr:WorldToMind"))], "excluded"),
    ("StandingDesiresGenuine", "a desire neither occurrent nor standing", [D, no("odsr:OccurrentDesire"), no("odsr:StandingDesire")], "excluded"),
    ("StandingDesiresGenuine", "a desire both occurrent and standing", ["odsr:OccurrentDesire", "odsr:StandingDesire"], "excluded"),
    ("AtMostOneStrength", "a desire with two strengths", [D, count("hasStrength", "min", 2)], "excluded"),
    ("StrengthIsMeasurable", "a strength whose degree is not a number", [some("strengthDegree", "xsd:string")], "excluded"),
    ("StrengthIsTransitive", "stronger than what is stronger than a third, and not than the third",
     [some("strongerThan", some("strongerThan", "p:Third")), no(some("strongerThan", "p:Third"))], "excluded"),
    ("MeansServeDesires", "an instrumental desire that serves no desire", ["odsr:InstrumentalDesire", no(some("isMeansTo", D))], "excluded"),
    ("MeansAreTransitive", "a means to a means to a third, and not to the third",
     [some("isMeansTo", some("isMeansTo", "p:Third")), no(some("isMeansTo", "p:Third"))], "excluded"),
    ("NotAboutItself", "a desire about itself", [D, r("hasObjectAttitude", "owl:hasSelf true")], "excluded"),
    ("BeliefMindToWorldFit", "a belief without mind-to-world fit", ["odsr:Belief", no(r("hasDirectionOfFit", "owl:hasValue odsr:MindToWorld"))], "excluded"),
    ("SatisfactionByStatesOfAffairs", "satisfied by something that is not a state of affairs", [some("isSatisfiedBy", no("odsr:StateOfAffairs"))], "excluded"),
    ("PropositionsAsStatesOfAffairs", "a proposition that is not a state of affairs", ["odsr:Proposition", no("odsr:StateOfAffairs")], "excluded"),
    ("DispositionsAreNotOccurrences", "a disposition that is an occurrence", ["odsr:Disposition", "odsr:Occurrence"], "excluded"),
    ("ArtificialBearers", "a desire of what is neither a person nor an animal", [D, some("hasBearer", no("[ a owl:Class ; owl:unionOf ( odsr:Human odsr:NonHumanAnimal ) ]"))], "possible"),
    (OPEN, "a desire without a strength", [D, count("hasStrength", "max", 0)], "possible"),
    (OPEN, "a desire with both directions of fit", [D, r("hasDirectionOfFit", "owl:hasValue odsr:MindToWorld")], "possible"),
    (OPEN, "a desire for a thing and for something to be the case", [D, some("hasContent", "odsr:StateOfAffairs"), some("hasContent", "odsr:ObjectContentItem")], "possible"),
    (OPEN, "a desire that falls under neither kind of content", [D, no("odsr:StateOfAffairsDesire"), no("odsr:ObjectDesire")], "possible"),
    (OPEN, "a desire both intrinsic and instrumental", ["odsr:IntrinsicDesire", "odsr:InstrumentalDesire"], "possible"),
    (OPEN, "a desire about a desire and about something else", ["odsr:SecondOrderDesire", some("hasContent", "odsr:StateOfAffairs")], "possible"),
    (OPEN, "a desire that is an intention", [D, "odsr:Intention"], "possible"),
]

# --- S. (name, extra turtle, what the shapes have to say, or None if nothing) ---
SHACL_TESTS = [
    ("S1 released files", "", None),
    ("S2 desire with no asserted content", """
odsr:testMuteDesire a odsr:Desire , owl:NamedIndividual ; odsr:hasBearer odsr:Nora .""", "Every desire must have at least one asserted content"),
    ("S3 commitsToFamily targeting a categorial stance", """
odsr:testConfusedTerm odsr:commitsToFamily odsr:DispositionCategory ; odsr:commitmentEvidence "test" .""", "commitsToFamily must target"),
    ("S4 a declaration without evidence", """
odsr:testShyDeclarer odsr:commitsToStructuralStance odsr:SingleBearer .""", "A declaration should carry evidence"),
    ("S5 a position that is taken and ruled out", """
odsr:testTorn odsr:commitsToCategorialStance odsr:MentalProcessCategory ;
    odsr:rulesOut odsr:MentalProcessCategory ; odsr:commitmentEvidence "test" .""", "A term cannot take a position and rule it out"),
    ("S6 a position on an axis that is left open", """
odsr:testUndecided odsr:commitsToContentStance odsr:ObjectContent ;
    odsr:noAttributableCommitmentOn odsr:ContentStanceAxis ; odsr:commitmentEvidence "test" .""", "A term cannot take a position on the content axis"),
    ("S7 a position that is ruled out, and another that is taken", """
odsr:testClear odsr:commitsToCategorialStance odsr:StateNotProcessCategory ;
    odsr:rulesOut odsr:MentalProcessCategory ; odsr:commitmentEvidence "test" .""", None),
    ("S8 a theory without a source", """
odsr:testRumour a odsr:TheoryOfDesire ; skos:definition "test" ; odsr:belongsToFamily odsr:ActionBasedFamily ;
    odsr:treatsAsConstitutive odsr:ActionMark ; odsr:impliesCategory odsr:DispositionCategory .""", "A theory must name its source"),
    ("S9 the deprecated category", """
odsr:testOldTerm odsr:commitsToCategorialStance odsr:OccurrentFeelingCategory ; odsr:commitmentEvidence "test" .""", "OccurrentFeelingCategory is deprecated"),
]

# --- V. (name, files to load, declaration to remove, expected) ---
# Each file is read with the local copies of the modules it imports.
VOCAB_TESTS = [
    ("V1 core: every class and property in use is declared", CORE, None, "all declared"),
    ("V2 commitments module: same, on its own", ["ontodesire-commitments.ttl"], None, "all declared"),
    ("V3 audit file: same", AUDIT, None, "all declared"),
    ("V4 theories module: same", ALL, None, "all declared"),
    ("V5 a borrowed property without declaration", ["ontodesire-commitments.ttl"], DCTERMS.license, "UNDECLARED"),
]


# --- Q. Invented terms, and what the comparison query (CQ4) has to say of them ---
TERMS = """
p:episode odsr:commitmentEvidence "test" ; odsr:commitsToCategorialStance odsr:OccurrentAffectiveEpisodeCategory ;
    odsr:commitsToContentStance odsr:ObjectContent ; odsr:noAttributableCommitmentOn odsr:FamilyAxis .
p:process odsr:commitmentEvidence "test" ; odsr:commitsToCategorialStance odsr:MentalProcessCategory ;
    odsr:commitsToContentStance odsr:ObjectContent ; odsr:deliberatelyUncommittedOn odsr:FamilyAxis .
p:state odsr:commitmentEvidence "test" ; odsr:commitsToCategorialStance odsr:StateNotProcessCategory ;
    odsr:rulesOut odsr:MentalProcessCategory , odsr:GoodBasedFamily ; odsr:noAttributableCommitmentOn odsr:FamilyAxis .
p:unclear odsr:commitmentEvidence "test" ; odsr:noAttributableCommitmentOn odsr:CategorialStanceAxis ;
    odsr:commitsToFamily odsr:GoodBasedFamily .
p:trope odsr:commitmentEvidence "test" ; odsr:commitsToCategorialStance odsr:MentalMomentCategory ."""
COMPARISONS = [  # two terms, axis, result, and what follows if both mean the same by the position
    ("episode", "process", "content", "same", ""),
    ("episode", "process", "category", "one is a case of the other", ""),
    ("episode", "trope", "category", "different", ""),
    ("process", "state", "category", "different", "the second rules out the first"),
    ("episode", "state", "category", "different", "the second rules out the first"),
    ("episode", "process", "theory", "open", ""),
    ("episode", "unclear", "category", "open", ""),
    ("state", "unclear", "category", "open", ""),
    ("state", "unclear", "theory", "open", "the first rules out the second"),
    ("episode", "state", "content", "not audited", ""),
]


def load(files, extra=""):
    # The imports are merged from the local files and then removed, so that nothing
    # is read from the network and no published module is mixed with a local one.
    g = merge([os.path.join(ROOT, f) for f in files])
    if extra:
        g.parse(data=PREFIXES + "@prefix skos: <http://www.w3.org/2004/02/skos/core#> ." + extra, format="turtle")
    return g


def owl_test(args):
    files, expectation, extra = args
    g = load(files, extra)
    if not expectation.startswith("INFERRED"):
        return "INCONSISTENT" if unsatisfiable(g) is None else "consistent"
    # Is it entailed? Then the opposite is inconsistent.
    g.parse(data=PREFIXES + "odsr:testAnonymousTheory a " + no("odsr:HolisticTheory") + " .", format="turtle")
    return "INFERRED holistic" if unsatisfiable(g) is None else "not inferred"


def position_tests(_=None):
    """All of P in one run of the reasoner: {number: 'excluded' or 'possible'}."""
    text = PREFIXES + "p:Third a owl:Class .\n"
    for i, (_, _, parts, _) in enumerate(POSITION_TESTS):
        text += f"p:P{i} a owl:Class ; rdfs:subClassOf {' , '.join(parts)} .\n"
    g = load(ALL)
    g.parse(data=text, format="turtle")
    found = unsatisfiable(g)
    return {i: "excluded" if f"P{i}" in found else "possible" for i in range(len(POSITION_TESTS))}


def undeclared_terms(files, drop=None):
    g = load(files)
    if drop is not None:
        g.remove((drop, RDF.type, None))
    builtin = tuple(str(ns) for ns in (RDF, RDFS, OWL, XSD))
    properties = {OWL.AnnotationProperty, OWL.ObjectProperty, OWL.DatatypeProperty}
    missing = {p for p in g.predicates() if not str(p).startswith(builtin)
               and not properties & set(g.objects(p, RDF.type))}
    missing |= {c for c in g.objects(None, RDF.type) if isinstance(c, rdflib.URIRef)
                and not str(c).startswith(builtin) and (c, RDF.type, OWL.Class) not in g}
    return sorted(missing)


def undocumented():
    """Classes, properties and positions without a label or a definition."""
    g = load(ALL)
    kinds = [OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, ODSR.TheoryFamily,
             ODSR.ContentStance, ODSR.CategorialStance, ODSR.StructuralStance, ODSR.CommitmentAxis,
             ODSR.CharacteristicMark, ODSR.Objection, ODSR.MonofactorialTheory, ODSR.HolisticTheory]
    terms = {s for k in kinds for s in g.subjects(RDF.type, k) if str(s).startswith(str(ODSR))}
    return sorted(str(t) for t in terms if (t, OWL.deprecated, None) not in g
                  and not ((t, RDFS.label, None) in g and (t, SKOS.definition, None) in g))


def lists_out_of_step(shapes):
    """The enumerations of the shapes against the individuals of the commitments module."""
    g = load(["ontodesire-commitments.ttl"])
    bad = []
    for prop, kinds in ((ODSR.commitsToFamily, [ODSR.TheoryFamily]), (ODSR.commitsToContentStance, [ODSR.ContentStance]),
                        (ODSR.commitsToCategorialStance, [ODSR.CategorialStance]), (ODSR.commitsToStructuralStance, [ODSR.StructuralStance]),
                        (ODSR.commitsTo, [ODSR.TheoryFamily, ODSR.ContentStance, ODSR.CategorialStance, ODSR.StructuralStance]),
                        (ODSR.rulesOut, [ODSR.TheoryFamily, ODSR.ContentStance, ODSR.CategorialStance])):
        declared = {s for k in kinds for s in g.subjects(RDF.type, k)}
        deprecated = set(g.subjects(OWL.deprecated, None))
        for shape in shapes.subjects(SH.path, prop):
            items = shapes.value(shape, SH["in"])
            if items is not None and set(Collection(shapes, items)) - deprecated != declared:
                bad.append(str(prop))
    return bad


def main():
    lines, ok = [f"# OntoDesire tests (owlready2 {owlready2.VERSION}, HermiT bundled)"], True

    def report(name, expected, got, detail=""):
        nonlocal ok
        ok &= expected == got
        lines.append(f"[{'PASS' if expected == got else 'FAIL'}] {name}: expected {expected}, got {got}{detail}")

    with ThreadPoolExecutor(max_workers=4) as pool:
        runs = [pool.submit(owl_test, t[1:]) for t in OWL_TESTS]
        positions = pool.submit(position_tests)
        for (name, _, expectation, _), run in zip(OWL_TESTS, runs):
            report(name, expectation, run.result())
        positions = positions.result()
    for i, (position, tried, _, expectation) in enumerate(POSITION_TESTS):
        report(f"P{i + 1} {position or 'left open'}: {tried}", expectation, positions[i])
    g = load(["ontodesire-commitments.ttl"])
    untested = {str(s)[len(str(ODSR)):] for s in g.subjects(RDF.type, ODSR.StructuralStance)} - {t[0] for t in POSITION_TESTS}
    report("P  positions without a test", "none", ", ".join(sorted(untested)) or "none")

    shapes = rdflib.Graph().parse(os.path.join(ROOT, "shapes", "ontodesire-shapes.ttl"), format="turtle")
    for name, extra, expected in SHACL_TESTS:
        _, results, _ = validate(load(ALL + AUDIT[:1], extra), shacl_graph=shapes, inference="none")
        said = sorted({str(m) for m in results.objects(None, SH.resultMessage)})
        got = expected if expected and len(said) == 1 and said[0].startswith(expected) else "; ".join(said) or "no complaint"
        report(name, f"'{expected}'" if expected else "no complaint", f"'{got}'" if said else got)

    with open(os.path.join(ROOT, "queries", "CQ04_compare_terms.rq"), encoding="utf-8") as fh:
        rows = {(str(x)[len(PROBE):], str(y)[len(PROBE):], str(axis)): (str(result), str(note))
                for x, y, axis, result, _, _, note in load(["ontodesire-commitments.ttl"], TERMS).query(fh.read())}
    say = lambda result, note: result + (f"; {note}, if they mean the same" if note else "")
    for i, (x, y, axis, *expected) in enumerate(COMPARISONS):
        report(f"Q{i + 1} {x} and {y}, {axis}", say(*expected), say(*rows.get((x, y, axis), ("no answer", ""))))

    for name, files, drop, expectation in VOCAB_TESTS:
        missing = undeclared_terms(files, drop)
        report(name, expectation, "UNDECLARED" if missing else "all declared", f" ({', '.join(missing)})" if missing and drop is None else "")
    report("V6 terms without a label or a definition", "none", ", ".join(undocumented()) or "none")
    report("V7 lists of the shapes that differ from the vocabulary", "none", ", ".join(lists_out_of_step(shapes)) or "none")

    lines.append("ALL PASS" if ok else "FAILURES PRESENT")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
