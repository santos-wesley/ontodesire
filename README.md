# OntoDesire

A reference ontology for **declaring theoretical commitments about desire**.

Philosophers disagree about what a desire is: a disposition to act, a disposition
to feel pleasure, a belief about what is good, and more. An ontology that has a
term for desire may follow one of these theories, exclude one, or leave the matter
open, and the people who use the term usually cannot tell which. OntoDesire lets
them state it, find it and compare it.

It has four parts:

- a small **vocabulary of declarations**, which any ontology can import to say what
  one of its terms assumes about desire;
- a **neutral core**: a class `odsr:Desire` that takes no side, twelve theories
  described as individuals (what each takes a desire to be, who defends it, what
  counts against it), and declarations of what the axioms of the core itself
  assume;
- an optional **module of classes**, one for what a desire is under each theory,
  for those who accept a theory or want to compare some;
- an **audit** of what existing ontologies assume about desire, with the passage or
  axiom that shows it.

Namespace: `https://w3id.org/ontodesire#` (prefix `odsr:`). The IRIs of the
ontologies resolve through w3id.org to the
[documentation](https://santos-wesley.github.io/ontodesire/) of the last release.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22037194.svg)](https://doi.org/10.5281/zenodo.22037194)

## Files

| File | What it is |
|---|---|
| `ontodesire-commitments.ttl` | The vocabulary of declarations, `https://w3id.org/ontodesire/commitments`. Import this alone to declare a position. It asserts nothing about the terms of the ontology that imports it |
| `ontodesire-core.ttl` | The core, `https://w3id.org/ontodesire`. Imports the vocabulary |
| `ontodesire-theories.ttl` | The classes for each theory, `https://w3id.org/ontodesire/theories`. Imports the core, which does not import it |
| `commitments-audit.ttl` | The audit, `https://w3id.org/ontodesire/audit` |
| `audit/` | The criteria of the audit (`CRITERIA.md`), what the axioms of the core assume, one by one (`core-axioms.tsv`), the bridges used to find what an ontology excludes, the texts of the issues sent to the audited projects, and a script that retrieves the sources |
| `benchmark/` | A test of which theories of desire the axioms of seven published ontologies rule out: the protocol, the search for the ontologies, the mappings and the program. It has not been run yet |
| `shapes/` | SHACL shapes for declarations, theories and data about desires |
| `queries/` | One SPARQL query for each competency question, and the results |
| `requirements/` | The requirements (`ORSD.md`), the literature review behind the questions, and the design decisions (`decisions.md`), which also say where each requirement is met |
| `tests/` | Tests of the axioms and shapes (`run_tests.py`) and of the requirements (`run_requirements.py`), and the results |
| `CHANGELOG.md` | What changed in each version |

## Declare a position

One triple for each axis, with the passage or the axiom that shows it:

```turtle
@prefix odsr: <https://w3id.org/ontodesire#> .

ex:Desire
    odsr:commitsToFamily          odsr:PleasureBasedFamily ;
    odsr:commitsToCategorialStance odsr:DispositionCategory ;
    odsr:deliberatelyUncommittedOn odsr:ContentStanceAxis ;
    odsr:rulesOut                 odsr:DoxasticStateCategory ;
    odsr:commitmentEvidence "quote the definition and the axioms here" .
```

- `commitsToFamily`, `commitsToContentStance` and `commitsToCategorialStance` say
  which theory the term follows, what desires are about, and what kind of thing
  they are.
- `deliberatelyUncommittedOn` says that you leave an axis open on purpose.
- `rulesOut` says that your axioms exclude a position.

These are OWL annotation properties. Importing the vocabulary leaves an OWL 2 DL
ontology in OWL 2 DL and changes nothing in what follows about its terms. (The
first point holds from 0.4.0 on. Release 0.3.0 lacked the declarations of the
Dublin Core and SKOS terms that it uses.) The SHACL shapes check that each
declaration points to a position on the right axis, that no term takes a position
and excludes it, and that the evidence is there.

## Use a theory

If you accept a theory of desire, import the module of classes and use the class for
it. For the sophisticated theory of action, on which a desire is a disposition to do
whatever one believes would bring about what is desired:

```turtle
<https://example.org/my-ontology> owl:imports <https://w3id.org/ontodesire/theories> .

ex:DesireToQuit rdfs:subClassOf odsr:SophisticatedActionDispositionalDesire .

# Only if you hold that EVERY desire is of this kind:
odsr:Desire rdfs:subClassOf odsr:BeliefGuidedDispositionToAct .
```

(The IRI of the module resolves from release 0.4.0 on. Until then, use the file.)

Query `CQ08` lists the class for each theory. The module does not say that any of
the theories is true. It makes one assumption about categories, that nothing is both
a disposition and something that happens, and declares it.

## Run the tests

```bash
python3 tests/run_tests.py          # axioms, shapes, vocabulary
python3 tests/run_requirements.py   # the requirements, against known answers
python3 queries/run_queries.py      # the competency questions
```

They need Java and the Python packages `rdflib`, `owlready2` and `pyshacl`. They read
only local files, so the results do not depend on the network. The parts that use
the audited ontologies need `audit/retrieve-sources.sh` first, because those files
are not redistributed here.

What they check, among other things:

- the core and the modules are consistent, and errors in the data are detected;
- each position that OntoDesire declares is the one that its axioms take: what it
  excludes is excluded, and what is said to be open is possible;
- each of the twelve theories is consistent with the core, and none follows from it;
- importing the vocabulary into three published ontologies changes none of their
  entailments.

## Limits

- The audit was coded by one person, the author. No coding has been confirmed in
  full by the maintainers of an audited ontology.
- The requirements have not been validated by users or domain experts.
- The theories are described from one survey, the entry *Desire* of the Stanford
  Encyclopedia of Philosophy (Schroeder 2015). Theories proposed later are missing,
  and the ontology says which ones it knows of.

## Contribute

The most useful contribution is to extend the audit: a declaration for a term of
another ontology, with quoted evidence, under the criteria in `audit/CRITERIA.md`.
Corrections are equally welcome, above all from maintainers of the audited
ontologies. Please open an issue or a pull request.

## Citation

See `CITATION.cff`. An article that describes the resource is in preparation.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE`.
