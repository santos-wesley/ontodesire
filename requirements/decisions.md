# OntoDesire 0.4.0: design decisions

What changed in the model since release 0.3.0, why, what else was considered and
what it costs. Each decision is of one of two kinds:

- **Requirement:** a requirement in [ORSD.md](ORSD.md) asked for it. The
  requirements and their tests were written before the change.
- **Correction:** the model said something that its source does not say, or two
  parts of it contradicted each other.

"The survey" is the entry *Desire* in the Stanford Encyclopedia of Philosophy
(Schroeder 2015), on which the ontology is based.

## 1. Where each requirement is met

| Requirement | Met by | Checked by |
|---|---|---|
| NFR1 Importing the declarations changes nothing | The commitments module has annotation properties only and declares the terms it borrows | `run_requirements.py`, on three published ontologies |
| NFR2 The core takes no side | `Desire` and its axioms | `run_requirements.py`, each theory added as a thesis about every desire |
| NFR3 Positions name their evidence, theories their source | `commitmentEvidence`, `dct:source` | `run_requirements.py`; shapes `EvidenceShape` and `TheoryShape` |
| NFR4 No theory is imposed | The theories module, which the core does not import (D8) | `run_requirements.py` |
| NFR5 Identifiers persist | `owl:deprecated` with `dct:isReplacedBy`; one page for each version | `run_requirements.py` |
| CQ1 Position of a term | `commitsTo...`, `rulesOut`, `StateNotProcessCategory` (D5) | `CQ01_positions.rq` |
| CQ2 Axes left open | `noAttributableCommitmentOn`, `deliberatelyUncommittedOn` | `CQ02_open_axes.rq` |
| CQ3 Positions of OntoDesire | The declarations in Section 12 of the core and [core-axioms.tsv](../audit/core-axioms.tsv) (D6) | `CQ03_own_positions.rq`; `run_tests.py`, tests P1 to P27 |
| CQ4 Comparison of two terms | The above and `isCaseOf` (D5) | `CQ04_compare_terms.rq`; `run_tests.py`, tests Q1 to Q10 |
| CQ5 Positions that cannot both hold | The theories module (D8) | Reasoner, in `run_requirements.py` |
| CQ6 Theories that an ontology rules out | The theories module and the bridges in `audit/bridges/` | Reasoner, in `run_requirements.py` |
| CQ7 Constitutive aspects | `treatsAsConstitutive`, `conditionalOn` (D1 to D3) | `CQ07_constitutive_marks.rq` |
| CQ8 What a desire is under a theory | `impliesCategory`, `readingClass` (D1, D8) | `CQ08_desire_under_theory.rq` |
| CQ9 Objections | `suffersObjection`, `answersObjection` (D4) | `CQ09_objections.rq` |
| CQ10 Whose, and about what | `hasBearer`, `hasContent` | `CQ10_bearer_and_content.rq` |
| CQ11 Standing or occurrent | `StandingDesire`, `OccurrentDesire` | `CQ11_standing_or_occurrent.rq` |
| CQ12 For its own sake or as a means | `IntrinsicDesire`, `InstrumentalDesire`, `isMeansTo` | `CQ12_own_sake_or_means.rq` |

## 2. The theories

### D1. The aspect and the category of a theory are separate

*Correction, and requirement CQ7 and CQ8.*

A theory of desire says two things. One is which aspect of mental life a desire
is made of, such as pleasure. The other is how a desire is related to it, such as
being a disposition to it or an episode of it. In 0.3.0 the marks said both at
once, and always said "disposition". The theory that desires are episodes of
pleasure therefore had the mark "disposition to pleasure" and the category
"episode".

Now the mark names the aspect only, and `impliesCategory` gives the category.
Together they give what a desire is under the theory. Theories that share an
aspect, such as the two hedonic ones, now share a mark.

- **Considered:** splitting each mark into a dispositional and an occurrent one.
  The marks would double, and theories that share an aspect would no longer share
  a mark, which CQ7 asks about.
- **Cost:** five marks and one category are deprecated. The new marks are
  `ActionMark`, `PleasureMark` and `GoodnessMark`.

### D2. A theory treats a mark as constitutive

*Correction.*

The property `identifiesDesireWith` could not be right for the holistic theories,
which have several marks: a desire is not identical with each of them.
`treatsAsConstitutive` says that the mark is part of what a desire is. With one
mark, a desire is that mark in the way given by the category. With several, a
desire has enough of them.

- **Cost:** the old property is deprecated. It is a subproperty of the new one, so a
  statement made with it also counts as one made with the new property. The marks that
  such statements point to are deprecated too (D1), and have to be replaced by hand.

### D3. A mark can depend on a condition

*Requirement CQ7.*

The simple and the sophisticated theory of action share the mark and the category.
What tells them apart is that, in the second, the actions are those that one
believes would bring about what is desired. `conditionalOn` states it.

- **Considered:** one mark for each theory. It would hide what they share.

### D4. Categories, objections and authors follow the survey

*Correction.* In 0.3.0, the statements below did not match it.

| Statement | In 0.3.0 | The survey | Now |
|---|---|---|---|
| Category of interpretationism | State type with a causal role | Desires "are not treated as internal state-types found in a causal network" (1.6) | `OrganismStateCategory`, new |
| Marks of interpretationism | Four | The same list as for functionalism (1.6) | Five |
| Objection from the causal priority of desire | Bears on the dispositional hedonic theory only | A difficulty for "pleasure-based theories" (1.2) | Bears on both |
| Objections from unactionable desires and from motivating beliefs | Bear on some theories of action | Directed at "action-based theories" (1.1) | Bear on the three |
| Jaworska | Defends a theory of desire | Offers a theory of caring, which one can read as one of desire (1.6) | `readingOfWorkBy`, new |
| Schueler | Defends the hedonic theory | Cited for a contrast between desire and judgement (1.2) | A note |

One rule now applies to all objections: one that the survey directs at a family is
linked to each theory of the family, unless the survey says that the theory
answers it. The survey reports no objection to the holistic theories. The class
`Objection` says that this does not mean that there are none.

`TheoryOfDesire` states which positions are not represented, and why. The deontic
theory is one of them.

## 3. Positions

### D5. Desire as a state, exclusions, and wider positions

*Requirement CQ1, CQ4 and CQ6.*

- `StateNotProcessCategory`: desire as a state, as opposed to a process. A term
  takes it only if its source separates the two. A superclass called "mental
  state" is not enough.
- `rulesOut`: the axioms of the source exclude a position. An ontology can leave
  open which theory is true and still exclude one of them. The record holds for the
  terms of that source. Query CQ4 therefore does not say that two terms exclude each
  other. It says that one rules out the other *if* both ontologies mean the same by the
  position.
- `isCaseOf`: a position is a case of a wider one. That desires are episodes of
  feeling is a case of their being mental processes. Without it, the query that
  compares two terms reports a disagreement where there is none.

### D6. OntoDesire declares what its axioms assume

*Requirement CQ3.*

The core takes no side between the theories, but its axioms assume things about
desires. Release 0.3.0 declared five such positions. Going through the core axiom by
axiom gave eleven more, and the theories module adds one (D8).
[core-axioms.tsv](../audit/core-axioms.tsv) has the status of the 60 axioms that
reach the class `Desire`: 17 carry a declared position, 3 are common ground and 40
only say what a term is used for.

The class `Desire` now also states that it leaves the content and the category of
desires open. For the second, `MentalState` had to be defined as an umbrella that
covers states, dispositions, episodes and processes.

- **A check that changed the list.** Two more positions looked as if the axioms
  took them: that no desire has both a thing and a state of affairs as content, and
  that no desire is about a desire and about something else. A reasoner showed that
  both kinds of desire are possible, so neither position was declared. Every
  declared position now has a test of what it excludes.
- **Considered:** removing the axioms instead of declaring them. It would leave too
  little for the use cases, which need a bearer, a content and the difference
  between standing and occurrent desires.
- **Limit:** the status of each axiom is a judgement of the author.

### D7. Strength and satisfaction

*Correction.*

- `strongerThan` was defined by the readiness to act on a desire. The survey notes
  that this way of defining strength is the one of action-based theories (2.3), so
  a theory had entered the core. The definition is now neutral.
- `isSatisfiedBy` applied to pro attitudes only. A belief or an intention that was
  said to be satisfied was therefore classified as a pro attitude, although the
  ontology itself says of beliefs that they can be satisfied. It now applies to
  mental states.

## 4. The theories module

### D8. A class for what each theory takes a desire to be

*Requirement NFR2, NFR4, CQ5, CQ6 and CQ8.*

`ontodesire-theories.ttl` has, for each theory, a class for the kind of thing that
the theory says a desire is, such as a disposition to act, and a class for the
desires that are of that kind, such as action-dispositional desire. The second is
the one to use for someone who accepts the theory.

- **Why the theories are individuals and these are classes.** One speaks *about* a
  theory: who defends it, what counts against it. One classifies desires *under*
  what the theory says they are.
- **Why the module is separate.** Whoever wants to declare a position does not need
  it, and the core stays neutral.
- **What is left out.** The thesis of each theory, that every desire is of its kind.
  With it, the module would take a side. The header of the file shows the axiom to
  add.
- **One assumption.** Nothing is both a disposition and an occurrence. With it, all
  twelve kinds can exist side by side, each theory is consistent with the core, and
  6 of the 66 pairs of theories cannot both be true of the same desire: the three
  dispositional theories against the two on which a desire is something that
  happens. The number depends on the assumption. If states were a third category
  that excludes the other two, it would be 41.
- **Considered:** leaving the classes to the users, with templates. Each user would
  repeat the same work, and CQ5 and CQ6 could not be answered.
- **Compared with published axioms.** Toyoshima, Barton and Grenier (2020, p. 150)
  write the hedonic theory as a disposition with two parts, one to take pleasure
  and one to take displeasure. Here it is a single class, because no requirement
  needs the parts.

## 5. Facets

### D9. Facets, not partitions

*Correction.*

Release 0.3.0 called four ways of grouping desires "partitions". Only one is: every
desire is either occurrent or standing, and none is both. `Facet` and `inFacet`
replace `PartitionCriterion` and `partitionedBy`, and Section 3 of the core says
for each facet whether its kinds exclude each other and whether they cover all
desires.

- **Considered:** turning the facet of order into a partition, by defining
  first-order desires as those that are about no pro attitude and second-order ones
  as those that are about some. A reasoner confirmed that it works. It was not done,
  because no requirement asks for it and it would change what `SecondOrderDesire`
  means.

## 6. Definitions and sources

### D10. Every class and property has a definition, and every theory its sources

*Requirement NFR3, and correction.*

In 0.3.0, more than half of the classes and most properties had none. The definitions
of the theories were rewritten as paraphrases. `dct:source` points to the section of
the survey that each one paraphrases, in an archived edition that does not change,
and `dct:bibliographicCitation` gives the primary works that the survey names.

- **Limit:** the definitions follow the survey. They were not checked against each
  primary work by an expert.

## 7. What was left as it is

The parts that meet no requirement ([ORSD.md](ORSD.md), section 8) are still there:
the order of a desire, whether it is innate or conscious, how desires originate, and
neural realizers. The classes `Preference`, `Wish`, `Craving`, `Goal`, `Purpose` and
`Inclination` are in the same situation.

## 8. What changed in the tests after they were published

The requirements and their tests were published before the model was changed. Run on
the new files exactly as they were published, the tests stop at CQ7 with an error in
the query. With only that query corrected they give the same result as the present ones
for every requirement.

| Change | Reason |
|---|---|
| Query CQ1 extended | It also says when the source itself declares the position. A query of 0.3.0 did, and the first version of this one did not |
| Query CQ7 corrected | It stopped with an error for a theory that shares no aspect with another one. No theory had such data before the model was changed, so nothing showed it |
| Query CQ4 rewritten | For a term that left an axis open, it could take what the term rules out for its position. It also gave as a fact an exclusion that depends on an assumption, against what the requirement says |
| Test of CQ4 stricter | It compares the whole answer, and not only how it starts |
| Test of CQ3 stricter | Every declaration has to name axioms that are in the files |
| Test of NFR1 completed | With ROBOT, it checks the OWL 2 DL profile of the three ontologies before and after the import. The first version checked the module alone |
| Test of NFR2 stricter | Each theory is added as a thesis about every desire, and the core must not lose a class. The first version asked only whether some desire could be what the theory says |
| Test of NFR5 stricter | It looks at the IRI and the version IRI of every ontology, and at the published copies |
| The reasoner is called directly | It is faster |

In ORSD.md, the paragraph on when the tests are run was brought up to date, and what it
says about the LOT methodology was corrected. The literature review was corrected after
the full texts of seven works were read (its section 2, point 5). No requirement and no
known answer has changed since they were published.
