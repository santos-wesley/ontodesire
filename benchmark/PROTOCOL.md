# What ontologies rule out about desire: protocol

| | |
|---|---|
| Written on | 2026-12-23, before the runs that it describes |
| Question | Which theories of desire do the axioms of published ontologies rule out for their terms for desire? |
| Extends | Requirement CQ6 ([ORSD.md](../requirements/ORSD.md)), which asks this of one ontology |
| Run by | `run_benchmark.py`, which writes `RESULTS.md` |

## Why

The audit in this repository says which positions the terms of other ontologies take.
It rests on reading their definitions, and one person did the reading. Here the answer
comes from the axioms of each ontology and a reasoner. What is left to judgement is the
mapping between terms, which is written down, justified and varied.

## Ontologies

Those found in the [search](SEARCH.md) that have a *class of their own* for desire,
wanting or the like and are published as an OWL file, and the BDI Ontology, which was in
the audit already. A class that an ontology only reuses counts for the ontology that
defines it. This is why the Mental Disease Ontology (MFOMD), which reuses *wanting* from
MF, is not in the list. If an ontology has several such classes of its own, the one
labelled *desire* is taken, or else the most general one.

| Ontology | Version | Term | Definition in the source |
|---|---|---|---|
| Mental Functioning Ontology (MF) | 2025-07-08 | *wanting*, MF:0000045 | "A mental process that involves thinking about a state of affairs that is not yet the case together with a desire for that state of affairs to come about" |
| Emotion Ontology (MFOEM) | 2025-07-31 | *feeling of desire*, MFOEM:000220 | "A subjective affective feeling that involves attraction to an imagined state of affairs" |
| Addiction Ontology (AddictO) | 2026-10-08 | *desire*, ADDICTO:0001127 | "A subjective emotional feeling which consists of a strong wanting or wishing to have something or for something to happen" |
| Behaviour Change Intervention Ontology (BCIO) | 2026-11-10 | *subjective want*, BCIO:050317 | "A subjective affective feeling that is an attraction to an imagined scenario involving anticipated pleasure or satisfaction" |
| Semanticscience Integrated Ontology (SIO) | 1.64 | *desire*, SIO:000825 | "a strong emotion of wanting to have something or wishing for something to happen" |
| COSMO | 0.90-1751 | `Desire` | "A Desire is DirectedFeeling within a 'IntentionalAgent' [...] that references some 'DesiredFutureSituation'" |
| BDI Ontology (FOSSR) | 0.5 | `Desire` | "represents a motivational mental state of an agent" |

They are not seven independent cases. MFOEM extends MF, AddictO and BCIO reuse classes
of both and of each other, and the four build on the Basic Formal Ontology (BFO).

In MF, MFOEM and BCIO the term is not called desire. It is a process that involves a
desire, or a feeling of attraction. What is excluded for them is excluded for that
process or that feeling, and the results name the term.

`retrieve.sh` downloads the files, and `SOURCES.sha256` has their hashes.

## What can be excluded

In the theories module, what six of the twelve theories say about desire uses one of
three notions. These are what can clash with the axioms of another ontology.

| Notion | Theories |
|---|---|
| A disposition | The simple and the sophisticated theory of action, the dispositional theory of pleasure |
| Something that happens | The neural-identity theory of pleasure, the theory of directed attention |
| A belief | Desire as belief in the good |

Theories that use the same notion get the same answer, so **results are counted by
notion**. Of the other six theories the module says only that a desire is a mental state
of some kind. No ontology could exclude them here, and they are not in the results.

## Mapping

1. Terms are mapped by their definitions and not by their names.
2. A notion is mapped to the class with which the ontology itself represents it. That
   class can say more than the notion does. In MF, for example, a belief is a disposition,
   and in COSMO believing is an event. **An answer is therefore about what the ontology
   calls by that word:** "excluded" for belief means that what falls under its term for
   desire cannot be what it calls a belief.
3. A class that covers only some of the things that fall under the notion is not mapped.
   It gives the reasoner nothing to clash with: that a desire is not one of those things
   does not show that it is not another one. If the class covers more than the notion, the
   notion is placed under it.
4. The term for desire itself is not mapped. The test is about it.

| Ontology | Something that happens (`Occurrence`) | `Disposition` | `Belief` |
|---|---|---|---|
| MF, MFOEM, BCIO | = *process*, BFO:0000015 | = *disposition*, BFO:0000016 | = *belief*, MF:0000041, "A mental disposition to represent a proposition to be true" |
| AddictO | = *process*, BFO:0000015 | = *disposition*, BFO:0000016 | none |
| SIO | = *process*, SIO:000006, "identifiable only through the unfolding of time, has temporal parts" | = *disposition*, SIO:000014, "the tendency of a capability to be exhibited under certain conditions" | none. *belief*, SIO:000360, is "a proposition that is believed to be true": what is believed, and not the state of believing it |
| COSMO | under `Event`, which includes states | = `Tendency`. A note in the source says that "[i]n BFO this Type is called 'Disposition'" | = `Believing`, "a stative Event [...] during which some 'IntentionalAgent' believes some proposition". `Belief` is a proposition |
| BDI | none. `MentalProcess`, "the cognitive operations through which an agent reasons upon, transforms, or generates mental content", covers only some of what happens (rule 3) | none | = `Belief`, a mental state |

The mappings are in `bridges/`, one file for each ontology.

In MF, MFOEM and BCIO beliefs are dispositions, and their terms for desire are processes.
The answer about beliefs then follows from the one about dispositions, and is not a second
finding.

Pleasure, which one of the theories needs as well, is not mapped. The classes for pleasure
in these ontologies are for an emotion, or for an intense form of satisfaction, and so
cover only some pleasures (rule 3).

## Test

For each ontology and each notion: can something fall under the term of the ontology and
under the notion? The axioms of the ontology, the mapping and the theories module are
merged, and HermiT decides. The runs are made for the six theories, and the program checks
that those with the same notion agree.

The theories module assumes that nothing is both a disposition and something that
happens. That axiom is taken out first, so that what is excluded is excluded by the
ontology. Then the run is repeated with it.

| Answer | Meaning |
|---|---|
| Excluded | Excluded by the axioms of the ontology |
| Excluded with the assumption | Only if nothing is both a disposition and something that happens |
| Not excluded | Neither. This does not mean that the ontology supports it |
| Not testable | The notion is not mapped, or the control below fails |

For the BDI Ontology one more assumption is tried and reported apart: that every mental
occurrence is one of its mental processes (`audit/bridges/fossr-bdi-assumption.ttl`).

**Checks.** If one of the first three fails, there is no result for the ontology.

1. The ontology is consistent on its own, and its term for desire is satisfiable.
2. The same holds after the merge.
3. What each theory says a desire is stays satisfiable.
4. *Control for each cell.* A new class is declared disjoint from the class to which the
   notion is mapped. The run has to find that the notion is excluded for the new class. If
   it does not, a clash would not have been noticed, and the cell is not testable.

**Dependence on the mapping.** For each exclusion, the run is repeated without each line
of the mapping. The result lists the lines that it needs.

**Size.** COSMO has 32,000 classes and tens of thousands of statements about
individuals. The reasoner gets the module that ROBOT extracts for the term for desire and
the classes in the mapping, without the individuals (`extract --method BOT --individuals
exclude`). Such a module keeps everything that follows about those terms from the axioms
on classes and properties. An exclusion that is found therefore holds for the whole file.
If none is found, one that depends on statements about individuals could have been
missed. For COSMO, check 1 is made on this module and not on the whole file.

**If the reasoner fails.** If HermiT rejects an ontology, or does not finish a run in ten
minutes, there is no result for it, and the reason is given.

**The program** was tried on three invented ontologies, with and without the axiom that
separates processes from dispositions and with a mapping that is too narrow, and on the
BDI Ontology (`python3 benchmark/run_benchmark.py --try`). The extraction of the module of
COSMO was tried as well, without the reasoner.

## What was known before the runs

- The result for the BDI Ontology, from requirement CQ6.
- That MF, MFOEM and the BDI Ontology can be merged with OntoDesire without a
  contradiction, and that *feeling of desire* and the `Desire` of the BDI Ontology cannot
  be equivalent if the mental processes of one are those of the other. Both were found in
  trials for the requirements.
- From looking for the classes to map: that the terms of all the ontologies but the BDI
  Ontology are under *process*, *event* or the like, and that the files of AddictO and
  BCIO have no disjointness axioms.

Most of the results can be guessed from this. The runs show which axioms and which lines
of the mapping they depend on.

## What the results cannot show

- That an ontology is at fault. To exclude a theory is not a defect. It is reasonable for
  an ontology of emotions to treat a feeling as a process, and none of the seven
  ontologies was made to choose between theories of desire.
- That the authors of an ontology reject a theory. An exclusion can follow from choices
  that were made for other reasons, such as the use of an upper ontology.
- That an ontology supports the theories that it does not exclude.
- That the mapping is right. One person made it.
