# OntoDesire 0.4.0: requirements

Ontology Requirements Specification Document, following the template of the
[LOT methodology](https://lot.linkeddata.es/). The questions come from the use
cases below and were tested against published work in
[literature-review.md](literature-review.md).

| | |
|---|---|
| Status | Accepted by the author on 2026-12-23 |
| Author | Wesley da Silva Santos |
| Created | 2026-12-23 |
| Applies to | OntoDesire 0.4.0 |

## 1. Purpose

Several theories compete over what a desire is. An ontology that has a term for
desire may follow one of them, exclude one, or leave the matter open, and the
people who use the term usually cannot tell which. OntoDesire lets them state
it, find it and compare it. It also describes the theories themselves, so that
someone who accepts one of them can put it to use.

## 2. Scope

**In scope:** positions on what a desire is, what it is about and which theory
is true of it; the theories, what each takes a desire to be, and the objections
they face; the structure of a single desire, as far as the use cases need it.

**Out of scope:** deciding between theories; how desires arise and lead to
action; what each theory predicts; the history of the theories.

## 3. Implementation language

OWL 2 DL for the ontology, SHACL for validation and SPARQL for the questions.

## 4. Intended users

- **U1.** People who maintain an ontology with a term for desire or a state
  close to it.
- **U2.** People who relate or combine such ontologies.
- **U3.** People who work with a theory of desire and need classes for it.

## 5. Intended uses

| | UC1. Declare | UC2. Align | UC3. Reuse | UC4. Use a theory |
|---|---|---|---|---|
| Who | U1 | U2 | U1, U2 | U3 |
| Situation | They want to record what a definition assumes | Two terms from different ontologies may or may not correspond | They are about to import a term, or several from different sources | They accept one of the theories, or want to compare some |
| They have | The term, its definition and its axioms | The two terms and what is recorded about them | The candidate terms | The theory |
| They get | The position on each axis, with the passage or axiom that shows it | Where the terms agree, where they differ, and whether the difference excludes one | What each term fixes, leaves open and rules out | What a desire is under the theory, the class to use, and what counts against it |
| It helps to decide | Whether to take a position, state neutrality or rewrite the definition | Equivalence, a weaker relation or none | Whether to import, redefine or look elsewhere | Which class to import and specialise |

**A real case of each**

- **UC1.** Toyoshima, Barton and Grenier (2020) write that their framework "is
  Humean", name the two axioms that make it so (p. 151), and say that they
  "remain neutral on the object of desire" (p. 148). The statements are in the
  text of an article. Nobody who only sees the terms would find them.
- **UC2.** The author of COSMO compared its class `Desire` with the relation
  `desires` of SUMO by hand, and recorded in a comment that the second "is not
  equivalent to 'Desire' in COSMO". No query finds that comment.
- **UC3.** A project that takes a desire to be a belief about what is good
  cannot reuse the class `Desire` of the BDI Ontology. The axioms of that
  ontology make beliefs and desires disjoint. One has to read the axioms to
  know.
- **UC4.** Toyoshima et al. wrote OWL axioms for three theories of desire
  (pp. 148–150). Someone who accepts another theory has to start from nothing.

## 6. Requirements

A requirement is met when its test passes. The tests are in
`tests/run_requirements.py`. They were written before the model was changed, and
were run on release 0.3.0 as well (`tests/REQUIREMENTS-0.3.0.txt`). The last column
says what that release was known to lack when the requirements were written. Where
the release has a query for a question, it is judged by that query. Where it has
none, the query of 0.4.0 is run on its data, and the result is reported apart.
Where each requirement is met is in [decisions.md](decisions.md).

### 6.1 Non-functional

| ID | Requirement | Reason | Check | Missing in 0.3.0 |
|---|---|---|---|---|
| NFR1 | Importing the vocabulary of declarations changes nothing in the ontology that imports it: neither its OWL 2 profile nor what follows about its terms | UC1, UC3; Dumontier and Villanueva-Rosales 2007; Halper et al. 2023 | Profile check and comparison of entailments on three published ontologies | **Tested: fails.** It took OWL 2 DL ontologies out of the profile, although its documentation said that it would not. Corrected since |
| NFR2 | The core takes no side: each theory is consistent with it | Borgo and Masolo 2010: silence is read as consistency with the alternatives | Reasoner, one test for each theory | The test, which needs the classes of NFR4 |
| NFR3 | Every recorded position names the passage or axiom that shows it, and every theory names its source | UC1, UC3; MIRO, item D.1 | SHACL | The sources of the twelve theories |
| NFR4 | No theory is imposed: the classes that follow from the theories are in a separate module, and the core does not import it | UC4; Dumontier and Villanueva-Rosales 2007 | Imports, and NFR1 for the module | The module |
| NFR5 | Identifiers persist: each version stays available, and a renamed term is deprecated, not deleted | MIRO, items F.2 and F.3; LOT | Resolution of the IRIs; every deprecated term has a replacement | Pages for the version IRIs, which do not resolve |

### 6.2 Functional: competency questions

*Known answer* is a case whose answer comes from a source, or from the axioms of
the ontology in question, and not from OntoDesire. The test compares the result
with it.

| ID | Question | Known answer | Missing in 0.3.0 |
|---|---|---|---|
| **UC1** | | | |
| CQ1 | Which position does a term take on each axis, and which passage or axiom shows it? | `Desire` in the BDI Ontology is a mental state and not a mental process. Two axioms say so: `Desire rdfs:subClassOf MentalState` and `MentalProcess owl:disjointWith MentalState` | A position for "mental state". The release records a causal role instead, which no axiom states |
| CQ2 | On which axes does a term leave the position open, and did its authors say so? | Toyoshima et al. leave the content of desires open and say so: "we remain neutral on the object of desire" (p. 148) | This case |
| CQ3 | Which positions does OntoDesire itself take, and which axiom carries each? | By its nature this is about OntoDesire. The test checks that every position names an axiom that is in the file | Some positions. That a desire has some content is one |
| **UC2** | | | |
| CQ4 | On which axes do two terms take the same position, take different ones, or leave the comparison open? | *Feeling of desire* in the Emotion Ontology is a process, by its superclasses. `Desire` in the BDI Ontology is a mental state that is not a mental process. They take different positions on this axis. That one excludes the other needs a further assumption: that a mental process in one is a mental process in the other | The query |
| CQ5 | Can two given positions both hold of the same desire? | That it is a disposition to act and that it is an episode of pleasure: no. In BFO, for example, a disposition is a continuant and an episode is an occurrent, and nothing is both | The classes, and the axiom that separates them |
| **UC3** | | | |
| CQ6 | Which theories of desire do the axioms of an ontology rule out? | The BDI Ontology rules out that a desire is a belief, because its axioms make beliefs, desires and intentions disjoint, and that a desire is one of its mental processes, which are disjoint from its mental states. That it rules out every theory on which a desire is a process needs the assumption that such processes are among its mental processes. The test states the assumptions it uses | The classes, and the test |
| **UC4** | | | |
| CQ7 | Which aspects of desire does each theory treat as constitutive, and which theories share an aspect? | The simple and the sophisticated theory of action share one, a disposition to act. They differ in what the agent believes (Schroeder 2015, section 1.1) | A way to tell those two apart |
| CQ8 | What kind of thing is a desire under each theory, and which class should someone who accepts the theory use? | One class for each theory. Under the theory based on pleasure, a disposition. Under the theory based on belief in the good, a belief (Toyoshima et al., p. 150) | The classes |
| CQ9 | Which objections bear on a theory, and which theory answers them? | The "double fault" objection bears on the sophisticated theory of action, and the teleofunctional theory answers it (Schroeder 2015, section 1.1) | Nothing known |
| CQ10 | Whose is a given desire, and what is it about? | Schroeder's example (2015, section 2.1): Nora's desire for tea, that she drink a cup of tea in the near future | The query. The data are there |
| CQ11 | Is a given desire standing or occurrent? | Schroeder's example (2015, section 2.4): Nora's desire to try new kinds of tea is standing | Nothing known |
| CQ12 | Is a given desire wanted for its own sake, as a means, or both? | Schroeder's example (2015, section 2.2): a father's desire for his child's welfare is both | This case |

CQ5 and CQ6 are answered with a reasoner, the others with SPARQL.

The LOT template also has an optional glossary of terms with their frequencies. It is
left out here.

## 7. How the requirements were obtained

LOT asks domain experts to take part in this step: the ontology engineers write
most of the requirements, and experts and users validate them (Poveda-Villalón et
al. 2022, section 3.1). None were available. Three sources took their place:

1. what release 0.3.0 says it is for, and what it is known not to do;
2. comments received on that release;
3. published work, reviewed under a written protocol.

A prototype of the module of classes was built before this document, to find out
whether it was feasible. No released file changed because of it.

These requirements have not been validated by a user or a domain expert. That is
a limitation of OntoDesire 0.4.0, and its documentation should say so.

## 8. What meets no requirement yet

Parts of the ontology that no use case asks for: the order of a desire (first or
second), whether it is innate or conscious, how desires originate, and neural
realizers. They stay until each is given a requirement, moved to a separate
module or deprecated.

## 9. Decisions taken with the requirements

- **For CQ1, a position is added: desire as a state, as opposed to a process.**
  Working rule: a term takes it when its source separates the two, by an axiom
  or a definition. A superclass that is merely called "mental state" is not
  enough, because the name is also used as an umbrella for everything mental. In
  COSMO, for instance, `MentalState` is a kind of event. The rule applies to
  OntoDesire too, whose own class `MentalState` is such an umbrella and has to
  say so.
- **For CQ6, the vocabulary gains a way to record that an ontology rules a
  position out.** Each record names an axiom, and a test derives the exclusion
  again with a reasoner.
