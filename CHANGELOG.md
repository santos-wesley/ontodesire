# Changelog

Versions follow semantic versioning. Each ontology file carries its version in
`owl:versionInfo` and `owl:versionIRI`.

## 0.4.0 (unreleased)

The first version with written requirements
([requirements/ORSD.md](requirements/ORSD.md)), which were set and tested before the
model was changed. The reasons for each change are in
[requirements/decisions.md](requirements/decisions.md).

### Added

- **Theories module**, `ontodesire-theories.ttl`: for each of the twelve theories, a
  class for the kind of thing that it says a desire is, and a class for the desires
  that are of that kind. `readingClass` links each theory to the second. The core
  does not import the module.
- **Vocabulary of declarations:** `rulesOut`, for positions that the axioms of an
  ontology exclude, as its own terms express them; `isCaseOf`, between a position and a wider one; the categories
  `StateNotProcessCategory` (a state, as opposed to a process) and
  `OrganismStateCategory` (a state of the whole organism); twelve structural
  positions.
- **What the core assumes.** Eleven more positions are declared, each with the axioms
  that take it. `Desire` also declares that it leaves the content and the category of
  desires open. `audit/core-axioms.tsv` has the status of every axiom on desire.
- **Core:** `treatsAsConstitutive`, `conditionalOn`, `readingOfWorkBy`, `Facet`,
  `inFacet`, `Condition` with `MeansBelief`, and the marks `ActionMark`,
  `PleasureMark` and `GoodnessMark`. A second worked example, a father's desire for
  his child's welfare, which is both intrinsic and instrumental.
- A definition for every class and property, and the sources of every theory and
  objection.
- Requirements, a literature review of the competency questions, and design
  decisions.
- `tests/run_requirements.py`, with one test for each requirement. In
  `tests/run_tests.py`, a test of what each declared position excludes, tests of the
  query that compares two terms, and checks of the vocabulary.
- `benchmark/`: the protocol and the program of a test of which theories the axioms of
  published ontologies rule out. It has not been run yet.
- Header metadata: creator, preferred prefix and namespace, prior version, and
  a version IRI for the audit file.

### Changed

- **Marks no longer name a category.** A mark is an aspect of mental life, such as
  pleasure. Whether a desire is a disposition to it or an episode of it is the
  category of the theory.
- **Corrections to the theories, following their source.** Interpretationism has the
  category `OrganismStateCategory` and the same five marks as functionalism. The
  dispositional hedonic theory has the category `DispositionCategory`. The objection
  from causal priority bears on both hedonic theories, and those from unactionable
  desires and from motivating beliefs on the three theories of action. Jaworska and
  Schueler are no longer given as defenders of a theory of desire.
- `strongerThan` and `DesireStrength` are no longer defined by the readiness to act,
  which is how one of the theories measures strength.
- `isSatisfiedBy` and `isSatisfied` apply to mental states, and not only to pro
  attitudes.
- `MentalState` is defined as an umbrella that includes processes.
- Queries are numbered as in the requirements, `CQ01` to `CQ12`. They replace `CQ-M1`
  to `CQ-M5` and `CQ-D1`, which remain in release 0.3.0.
- **Audit criteria.** The category of a state with a causal role needs a source that
  defines desires by their causes and effects. New criteria for states as opposed to
  processes, for exclusions and for structural positions. The status of the four
  issues is stated with dates. The issue for the FOSSR BDI ontology has not been
  filed.

- **Audit codings.** The desire of the BDI Ontology is a state, as opposed to a
  process, instead of a state with a causal role. Its content and what it rules out
  are recorded. The category is recorded as declared by the source, which 0.3.0
  denied. The category of `sumo:desires` is recorded as not attributable. Two
  new entries for Toyoshima, Barton and Grenier (2020). See the recoding log in
  `audit/CRITERIA.md`.

### Deprecated

Each term has a replacement, given by `dct:isReplacedBy`.

| Term | Use |
|---|---|
| `identifiesDesireWith` | `treatsAsConstitutive` |
| `ActionDisposition`, `ActionProductionFunction` | `ActionMark` |
| `PleasureDisposition` | `PleasureMark` |
| `GoodBeliefDisposition`, `GoodAppearanceDisposition` | `GoodnessMark` |
| `OccurrentFeelingCategory` | `DispositionCategory` |
| `PartitionCriterion`, `partitionedBy` | `Facet`, `inFacet` |

### Fixed

- **OWL 2 DL.** The modules now declare the Dublin Core, SKOS, VANN and FOAF
  terms they use. In 0.3.0 these declarations were missing, so the modules fell
  outside the profile, and so did any OWL 2 DL ontology that imported the
  commitments module. One reading changes: `foaf:name` is now a data property,
  so the names of philosophers are data property assertions.
- **Audit, SUMO entry.** The note on `sumo:desires` now quotes the maintainer's
  response. The earlier paraphrase said more than the response does: it does
  not address the axiom that maps `wants` to possession.

## 0.3.0 (2026-08-20)

First public release.

### Changed since 0.2.0

- `Belief` and `Desire` are no longer disjoint. The axiom contradicted
  desire-as-belief theories, which the ontology represents.
- `FirstOrderDesire` lost a restriction that was vacuous.
- The good-based mark was split in two, belief and appearance, because Lewis's
  objection applies only to the first.
- `MonofactorialTheory` and `HolisticTheory` became defined classes, so a
  reasoner classifies theories by their number of marks.
- The hedonic neural-identity theory now implies an occurrent-episode category.
- `generates` became an annotation property, because its values are classes.
- A desire has at most one strength, instead of exactly one.
- Audit codings were revised under explicit criteria. Two theory-family
  attributions were withdrawn. See the recoding log in `audit/CRITERIA.md`.

### Added

- `owl:AllDifferent` axioms, without which the cardinality axioms could not be
  violated.
- Structural stances, axis-specific properties and audit-outcome properties in
  the commitments module, and the core's declarations about itself.

## 0.2.0

Not published in this repository.
