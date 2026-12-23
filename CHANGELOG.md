# Changelog

Versions follow semantic versioning. Each ontology file carries its version in
`owl:versionInfo` and `owl:versionIRI`.

## 0.4.0 (unreleased)

### Fixed

- **OWL 2 DL.** The modules now declare the Dublin Core, SKOS, VANN and FOAF
  terms they use. In 0.3.0 these declarations were missing, so the modules fell
  outside the profile, and so did any OWL 2 DL ontology that imported the
  commitments module. One reading changes: `foaf:name` is now a data property,
  so the names of philosophers are data property assertions.
- **Audit, SUMO entry.** The note on `sumo:desires` now quotes the maintainer's
  response. The earlier paraphrase said more than the response does: it does
  not address the axiom that maps `wants` to possession.
- **Audit criteria.** The status of the four issues is stated with dates. The
  issue for the FOSSR BDI ontology has not been filed.

### Added

- Header metadata: creator, preferred prefix and namespace, prior version, and
  a version IRI for the audit file.
- Tests V1 to V4: every class and property in use is declared.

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
