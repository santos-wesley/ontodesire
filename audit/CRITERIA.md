# Audit criteria (v0.4.0)

This document states the criteria under which positions on desire are attributed to
the terms of other ontologies, in `commitments-audit.ttl`, and to OntoDesire itself.
It exists so that the audit can be proved wrong: anyone can apply the criteria to
the quoted evidence again and compare the result.

## Unit of analysis

One *term* (class or predicate) per source that represents desire or the
closest cognate conative state, identified by searching the source's labels
and definitions for "desire", "want", and cognates. For each term, three
axes are coded separately: theory, content and category. A fourth, structure, is
used for OntoDesire's own axioms.

## Criteria

**C1. Theory family** (`odsr:commitsToFamily`). Attributable **only if** the
source's definition or axioms say what desire itself is in the terms of one
family: a definitional identification or equivalence ("to desire p is to …", an
equivalence axiom, or a genus that is what the family says a desire is). The
following do **not** license the attribution of a family:

- descriptions of desire's *functional role* in an architecture (input to
  deliberation, driver of decision-making), which are compatible with several
  theories;
- representation of an *associated state* (e.g. the feeling of desire) rather
  than desire itself, which is a decision about scope;
- subclass structure that merely *suggests* a reading.

**C2. Content** (`odsr:commitsToContentStance`). Attributable only if
the source's axioms or definitions fix the content kind of the term (e.g. a
domain or range axiom that types the object as a formula or a state of affairs, or
a definition that speaks of states of affairs).

**C3. Category** (`odsr:commitsToCategorialStance`). Attributable
only if the term's placement in the source's own taxonomy, or its explicit
definition, fixes an ontological category (e.g. a subclass of *mental process* or
of *affective representation*). Two categories need more than a name:

- *A state, as opposed to a process.* The source has to separate the two, by an
  axiom or a definition. A superclass that is called "mental state" is not enough,
  because the name is also used as an umbrella for everything mental. OntoDesire
  uses it so. In COSMO, `MentalState` is a kind of event.
- *A state with a causal role.* The source has to say that its causes and effects
  are what makes a state a desire. A description of what desires do in an
  architecture is not enough, for the same reason as in C1.

**Referent scoping (C2 and C3).** When the audited term represents a
desire-*cognate* rather than desire itself (e.g. MFOEM's *feeling of desire*,
MF's *wanting*), C2 and C3 attributions code the content kind and category that the
source fixes **for that term's referent**, and not a thesis about desire in
general. Only C1 concerns what desire itself is, which is why an
associated state or a role blocks C1 but not C2 and C3. The labels of the
positions ("desire as …") are read in this way in the audit.

**C4. Structure** (`odsr:commitsToStructuralStance`). Used for the axioms of
OntoDesire.

1. An axiom is examined if it mentions `Desire`, one of its superclasses or
   subclasses, or a property that has one of them in its domain or range. A script
   makes the list (`tests/axioms.py`).
2. An examined axiom takes a structural position if it excludes a position that
   someone holds, or a plausible way of modelling, which has to be named. If not, it
   is common ground or a definition, and the reason is given.

The result is in `audit/core-axioms.tsv`. The first step is mechanical. The second
is a judgement.

**Exclusions** (`odsr:rulesOut`). A term rules out a position only by the axioms
of its source, never by what a text suggests. The record names the axioms. A
reasoner has to derive the exclusion again (`tests/run_requirements.py`, CQ6),
through a file in `audit/bridges/` that states which terms of the source are taken
to match which terms of OntoDesire.

## Outcomes

Each axis of each term has exactly one of these outcomes, **each
machine-readable**. Query CQ2 lists the open axes and tells the last two apart.

| Outcome | Meaning | Machine-readable form |
|---|---|---|
| Attributable | The criterion is met. The coding is asserted with quoted evidence | a `commitsTo*` triple |
| Not attributable | The published text and axioms do not settle the axis. A reading that they suggest goes in the note | `odsr:noAttributableCommitmentOn <axis>` |
| Left open on purpose | The authors say that they take no position | `odsr:deliberatelyUncommittedOn <axis>` |

If the source itself states and argues for its position, the triple
`odsr:declaredBySourceOn <axis>` is added to the first. To argue for a position is to
give a reason for it. A statement without a reason is evidence for the coding, and not a
declaration. On content there are two such cases: the documentation of `desires` in
SUMO, and the comment on `refersTo` in the BDI Ontology, which says why the property is
needed, but not why a desire has to be about a state of the world.

For three of the four ontologies whose files were audited, an article by their authors
was consulted as well: [Zuppiroli et al. (2026)](https://doi.org/10.1016/j.websem.2026.100885)
for the BDI Ontology, [Hastings et al. (2012)](https://philarchive.org/rec/HASRMF) for MF
and [Hastings et al. (2011)](https://ceur-ws.org/Vol-833/paper10.pdf) for MFOEM. The last
two do not discuss the audited terms. For SUMO, the documentation in the file was used.

Findings *outside* the C1 to C3 axes (e.g. BDI's `isMotivatedBy some Belief`
formation axiom) do not receive codings, but are recorded in the entry's
`commitmentNote` for the maintainers' attention.

**"Not attributable" is a finding too.** It says that whoever reads the published
definition cannot tell which position the term takes.

## Evidence discipline

- Every attribution carries a verbatim quotation (`odsr:commitmentEvidence`).
- Sources are pinned: OBO releases by version IRI date, GitHub sources by
  commit hash, and all retrieved files by SHA-256
  (`audit/retrieve-sources.sh` records them).
- File-audited entries use the source's own IRIs; paper-based entries use
  proxy IRIs in the OntoDesire namespace (`odsr:proxy-<source>-<Term>`).

## Validation status and maintainer engagement

The coding was done by the author of OntoDesire alone. No second person has coded
the terms. To invite correction, reconstructions are filed with the
source projects' issue trackers (texts in `audit/issue-drafts/`), and what the
maintainers answer is quoted in `odsr:commitmentNote`. Status on 2026-12-23:

| Source | Issue | Filed | Status |
|---|---|---|---|
| Emotion Ontology (MFOEM) | [#8](https://github.com/jannahastings/emotion-ontology/issues/8) | 2026-08-21 | open |
| Mental Functioning Ontology (MF) | [#11](https://github.com/jannahastings/mental-functioning-ontology/issues/11) | 2026-08-21 | open |
| SUMO | [#614](https://github.com/ontologyportal/sumo/issues/614) | 2026-08-21 | one maintainer response (2026-08-21), consistent with the content coding, silent on the other points; closed 2026-09-24 |
| BDI Ontology (FOSSR) | not filed | | |

No coding has been confirmed in full by a maintainer. Every coding here should
be read as a documented reconstruction open to correction, not as a settled
attribution.

## v0.2.0 → v0.3.0 recoding log

| Term | v0.2.0 coding | v0.3.0 coding | Reason |
|---|---|---|---|
| MFOEM:000220 | PleasureBasedFamily + OccurrentFeelingCategory + StateOfAffairsContent | StateOfAffairsContent + OccurrentAffectiveEpisodeCategory; family **not attributable** | C1: definition characterizes the *feeling of* desire, not desire; category corrected to occurrent episode (the term is a feeling, not a disposition to feelings). |
| MF:0000045 | MentalProcessCategory + StateOfAffairsContent | unchanged (+ explicit "essence undetermined by circularity") | Already conforming. |
| sumo:desires | StateOfAffairsContent | unchanged (+ explicit "essence not attributable") | Already conforming. |
| bdi:Desire | ActionBasedFamily + CausalRoleStateCategory | CausalRoleStateCategory; family **not attributable** | C1: motivational-role description does not identify desire with disposition-to-act. |
| UFO-C Desire | StateOfAffairsContent + MentalMomentCategory (minted `w3id.org/ufo-c/Desire`) | unchanged coding; subject moved to `odsr:proxy-UFOC-Desire` | Provenance convention: no IRIs minted in namespaces we do not control. |

## v0.3.0 → v0.4.0 recoding log

| Term | v0.3.0 coding | v0.4.0 coding | Reason |
|---|---|---|---|
| bdi:Desire, category | CausalRoleStateCategory | StateNotProcessCategory | C3: two axioms separate states from processes. The causal role came from a description of what desires do, which does not say that this is what makes a state a desire. |
| bdi:Desire, content | nothing recorded | StateOfAffairsContent | C2: every mental entity refers to a world state, by an axiom on `MentalEntity` and the range of `refersTo`. |
| bdi:Desire, exclusions | nothing recorded | rules out MentalProcessCategory and DoxasticStateCategory | Derived by a reasoner from two disjointness axioms. |
| bdi:Desire, declaration | "Undeclared" | category **declared by the source** | The article on the ontology says that mental states are "endurants", and the activities that change them "perdurants", and gives a reason (Zuppiroli et al. 2026, p. 4). |
| sumo:desires, category | nothing recorded | **not attributable** | C3: the term is a relation, and nothing says what kind of thing the desire is. |
| Toyoshima et al. (2020), dispositional and occurrent desire | no entry | DispositionCategory and MentalProcessCategory, both declared by the source; content **left open on purpose**; theory **not attributable** | New, paper-based. |
| MFOEM:000220, MF:0000045, UFO-C Desire | | unchanged | The evidence for MFOEM:000220 now gives its superclasses up to *process*. |
