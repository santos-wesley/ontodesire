# Literature review behind the competency questions

This review supplies the needs from which the requirements of OntoDesire 0.4.0
are derived. The LOT methodology asks domain experts to take part in this step:
the ontology engineers write most of the requirements, and experts and users
validate them (Poveda-Villalón et al. 2022, pp. 3–6). None were available, so
published work takes their place, and this file records how it was used.

## 1. Protocol

Written on 2026-12-23, before the search.

**Question.** What do the authors of related work want to find out, or say
cannot be found out, in these four situations?

- **A. Desire and neighbouring mental states.** They represent desire, belief,
  intention, motivation or emotion in an ontology.
- **B. Rival theories.** They represent the competing theories of a domain in a
  structured form.
- **C. Reuse and alignment.** They compare, reuse or align ontologies whose
  terms may rest on different assumptions.
- **D. Documentation.** They set out what the authors of an ontology should
  state about such assumptions.

**Sources.** OpenAlex, searched in titles, abstracts and keywords; the
references and citations of the works that turn out to be central; web search
for workshop papers and preprints that OpenAlex lacks; and the works already
cited by the project. No limit on year. English only.

**Inclusion.** A work is included when it meets both conditions:

1. It represents one of these subjects in an ontology or structured vocabulary,
   or studies how ontologies are reused, aligned or documented.
2. It states a question, a need or a problem that can be written as a question
   an ontology should answer. The passage must be located and quoted.

**Exclusion.** Agent programming work that uses "desire" only as a data
structure; works whose passage cannot be located in the text or abstract that
was read; duplicates of the same work.

**Extraction.** For each work: what was read (full text or abstract only), the
passage, and the question it raises. Extraction goes work by work. Questions are
grouped only afterwards.

**Derivation.** A question enters the requirements when at least one work from
outside this project raises it and it belongs to a use case. The six competency
questions of release 0.3.0 get no privilege: each is kept if the review supports
it, reworded if the works ask something different, and dropped if nothing
supports it.

## 2. Search

Run on 2026-12-23 in OpenAlex, limited to scholarly works. For each query, the
titles and abstracts of the first results by relevance were screened. The rest
of each list was not.

| Situation | Query | Results | Screened |
|---|---|---|---|
| A | `ontology AND (desire OR "belief desire intention" OR "mental states" OR "conative states") AND ("formal ontology" OR "foundational ontology" OR "reference ontology" OR "ontology of mind" OR OWL)` | 268 | 30 |
| A | `ontology AND "competency questions" AND (emotion OR "mental state" OR motivation OR belief OR intention OR "mental functioning" OR behaviour OR cognition)` | 29 | 29 |
| A | `ontology AND (craving OR wanting OR desire OR motivation) AND (addiction OR "behavioural science" OR psychology) AND ("definitions" OR "ambiguity" OR "same term" OR "inconsistent" OR disagreement) AND (OWL OR "formal ontology" OR "ontology development")` | 1 | 1 |
| B | `ontology AND ("theories of emotion" OR "emotion theories" OR "psychological theories" OR "behaviour change theories" OR "behavior change theories" OR "competing theories" OR "rival theories") AND (represent OR formalize OR compare OR model)` | 255 | 30 |
| B | `ontology AND philosophy AND ("philosophical theories" OR "philosophical positions" OR philosophers OR "philosophical ideas") AND (represent OR "knowledge base" OR "semantic web" OR OWL)` | 745 | 25 |
| B, D | `EmotionML OR "emotion markup language" OR ("emotion model" AND vocabulary AND ontology AND annotation)` | 35 | 15 |
| C | `"ontological commitments" AND ontology AND (explicit OR declare OR document OR transparent) AND (reuse OR alignment OR interoperability OR integration OR selection)` | 94 | 30 |
| C | `("foundational ontology" OR "foundational ontologies" OR "top-level ontologies" OR "upper ontologies") AND (selection OR comparison OR mediation OR "ontology matching" OR alignment)` | 408 | 30 |
| C | `"top-level ontologies" AND ("ontological commitments" OR "ontological choices") AND (survey OR framework OR assessment)` | 1 | 1 |
| C | `"ontology reuse" AND (obstacles OR reasons OR practice OR barriers OR survey OR why)` | 246 | 25 |
| C | `"ontology alignment" AND (inconsistency OR unsatisfiable OR incoherent OR "logical conflicts" OR "consistency principle") AND (repair OR assessment OR evaluation)` | 125 | 12 |
| C | `("jingle fallacy" OR "jingle-jangle" OR "construct proliferation") AND (ontology OR taxonomy OR vocabulary)` | 23 | 12 |
| D | `ontology AND ("design rationale" OR "modelling decisions" OR "modeling decisions" OR "design decisions") AND (document OR record OR capture OR metadata) AND (OWL OR "ontology engineering")` | 27 | 25 |
| Method | `"competency questions" AND ontology AND (retrofitting OR "existing ontologies" OR roles OR survey OR practice OR types)` | 304 | 25 |

The 32 works that cite Toyoshima et al. (2020) were screened as well.

**Where this review departs from its protocol**

1. **A list already existed.** Earlier on the same day, before the protocol was
   written, a draft of eleven requirements and four use cases had been drawn
   from the documentation of release 0.3.0, from its known limits and from
   comments received on it. A prototype of the module of classes had also been
   built, to see whether it was feasible. The review therefore tests a list as
   much as it produces one. Section 4 says what happened to each item.
2. **An earlier search supplied two sources.** Ontology registries and the files
   of upper ontologies had been searched that day. COSMO and Extended DnS come
   from there.
3. **A second index was used.** SciSpace was searched six times, because several
   abstracts are missing from OpenAlex. It brought five works that the queries
   above had not: Borgo and Masolo (2010), De Giorgis and Gangemi (2022), De
   Oliveira et al. (2018), Khan and Keet (2016) and López-Gil et al. (2016).
4. **Some works were looked up by name,** because they were already known:
   Jiménez-Ruiz et al. (2011), Khan and Keet (2012), Matentzoglu et al. (2018) and
   Pasin and Motta (2011).
5. **Seven full texts were read later.** Eight works were first read as abstracts.
   Seven of them were then read in the full text, and three things changed. Garbacz
   and Trypuz (2011) was included. De Oliveira et al. (2018) was taken out, because
   its text is in Portuguese and the protocol admits English only. The description of
   Lean (2021) in section 5 was corrected: it had made the author's position stronger
   than it is. Checking the reference of Garbacz and Trypuz (2011) also led to the longer
   version of their work, from 2013, which was added.

## 3. Works included

*Read* says what was available: the full text, whose relevant sections were
read, or the abstract only. *Kind* says how the question was obtained: **Q**, the
work asks it; **N**, the work states the need; **P**, the work states a problem
that is turned into a question here; **E**, the work is an example of the
practice. Questions are numbered as in section 4.

### A. Desire and neighbouring mental states

| Work | Read | Passage | Kind | For |
|---|---|---|---|---|
| Toyoshima, Barton and Grenier (2020), an ontology of belief, desire and intention | Full text | "We will consider how each theory of desires can be formally characterized in OWL within our ontological framework for the BDI entities" (p. 148) | Q | CQ8 |
| | | "we could keep (IntO)/(IntP) but should reject (DesO)/(DesP)", on the axioms that one theory would rule out (p. 149) | P | CQ5, CQ6 |
| | | On earlier ontologies: belief, desire and intention "would tend to be loosely characterized, especially so that their parent types are identified, but sometimes with no further detailed examination" (p. 140) | P | CQ1 |
| | | "we remain neutral on the object of desire" (p. 148); "our framework is Humean" (p. 151) | E | CQ2, CQ3 |
| | | "Dispositional desire: A disposition that can be realized in an occurrent desire" (p. 144) | E | CQ11 |
| | | "the notion of instrumental desire", as future work (p. 153) | E | CQ12 |
| Zuppiroli et al. (2026), the BDI Ontology | Full text of the preprint | "What mental states (i.e. [beliefs], desires, and intentions) does an agent hold?"; "What is the world state that a given mental state is about?" (p. 4) | Q | CQ10 |
| | | "Mutual disjointness among :Belief, :Desire, and :Intention is enforced as a global axiom" (p. 6) | P | CQ6 |
| Biccheri, Ferrario and Porello (2020), an ontology of needs | Full text | "at least three different concepts are connected with the use of the term 'need'" (p. 126) | P | CQ4 |
| | | "The motivation is to propose an ontology of need that is hospitable to different views of mental states" (p. 135, note 20) | E | CQ2 |
| | | "Goals can be subdivided in end goals and instrumental goals" (p. 133) | E | CQ12 |
| López-Gil, Gil and García (2016), an ontology of learners' emotions and motivation | Full text | "without committing to a particular way of organizing these emotional responses" (p. 1) | E | CQ2 |
| COSMO 0.90, comment on the class `Desire` | OWL file | On SUMO's `desires`: "The SUMO relation is described here for reference, but is not equivalent to 'Desire' in COSMO" | E | CQ4 |
| Extended DnS, comment on the class `desire` | OWL file | "It is difficult to say more than that without reusing an ontology of cognitive states" | E | CQ2 |

### B. Rival theories

| Work | Read | Passage | Kind | For |
|---|---|---|---|---|
| De Giorgis and Gangemi (2024), the Emotion Frame Ontology | Full text | "since different theories see different parts of those relations, we also need to talk about what parts of those relations are used in what theory" (p. 5) | N | CQ7 |
| | | "Each emotion theory [...] is modeled in a separate module importing EmoCore" (p. 6) | E | CQ8 |
| Hale et al. (2020), a system for representing 76 theories of behaviour change | Full text | It will "be possible to determine which theories are mutually inconsistent (i.e. cannot both be true)", as a next step (p. 12) | N | CQ5 |
| | | "the same labels are used to describe different constructs"; the need to "allow comparisons in terms of content, scope, and predictions" (p. 3) | P, N | CQ4 |
| | | "The database can be searched by the name of any construct in any theory" (p. 7) | E | CQ7 |
| | | Better representations "may also enhance the selection and application of theories" (p. 3) | N | CQ8 |
| Pasin and Motta (2011), an ontology of philosophical ideas | Author's manuscript | "This pathway retrieves ideas having the same name but a different meaning than the selected one" (ms. p. 23) | Q | CQ4 |
| | | Views "influence and support/contrast each other, and be-supported by arguments" (ms. p. 16) | N | CQ9 |
| | | On its own classes and relations: "that is where lies the ontological commitment" asked of every user (ms. p. 7) | E | CQ3 |
| De Giorgis and Gangemi (2022), Exuviae, an ontology for comparing theories | Full text | "possible equivalences, conflicts, and mutual completions may arise" (p. 2) | N | CQ5 |

### C. Reuse and alignment

| Work | Read | Passage | Kind | For |
|---|---|---|---|---|
| Borgo and Masolo (2010), the foundations of DOLCE | Full text | Foundational ontologies "must be mutually transparent by making explicit their ontological stands and formal constraints" (p. 279) | N | CQ1 |
| | | "whenever a foundational ontology does not make an explicit commitment with respect to an ontological topic, it is assumed that the ontology is consistent with alternative ontological positions in that topic" (p. 279) | N | CQ2, CQ6, NFR2 |
| | | An ontology should be usable "by describing explicitly the basic assumptions and the formal constraints on which it relies" (p. 279) | N | CQ3 |
| Keet and Khan (2013), mediation between foundational ontologies | Full text | "entities that seem similar fall in contradicting or disjoint classes", which "may cause inconsistencies when performing mapping" (p. 4) | P | CQ5 |
| Jiménez-Ruiz et al. (2011), compatibility of medical ontologies | Full text | New logical consequences help to "detect inherent incompatibilities between the source ontologies" | N | CQ5, CQ6 |
| Khan and Keet (2012), ONSET | Full text | "developers have difficulty with choosing the appropriate foundational ontology, and why" (p. 237) | P | CQ1 |
| | | The table of the commitments of four foundational ontologies has the value "Unclear" for some of those of GFO and SUMO (p. 241) | E | CQ2 |
| Khan and Keet (2016), ROMULUS | Full text | "increased the need for a coordinated and structured comparison and elucidation of modelling decisions" (p. 19) | N | CQ4 |
| | | Improvements to a model "may end up to be incompatible if the improvements rest on different philosophical assumptions represented in different foundational ontologies" (p. 19) | P | CQ5 |
| Fernández-López et al. (2019), why ontologies are not reused | Author's manuscript | "the heterogeneity between the needed conceptualization and that of available ontologies, as well as the deficiencies in some of such ontologies (concerning documentation, licensing, etc.) are important obstacles for reusing ontologies" (ms. p. 1) | P | CQ1 |
| | | Ontologies "assume different world views". One that imports two of them can hold "a contradiction in the intended meaning of the terms" that a reasoner does not find (ms. p. 7) | P | CQ5 |
| Halper et al. (2023), guidelines for reuse | Abstract | "reuse comes with its own potential problems involving ontological commitment, granularity, and ambiguity" | P | CQ1, NFR1 |
| Dumontier and Villanueva-Rosales (2007), ontologies in three layers | Full text | "when faced with overly constrained semantics that one might partially reject, might one instead prefer reduced ontological commitment?" (p. 1) | Q | NFR1, NFR4 |

### D. Documentation

| Work | Read | Passage | Kind | For |
|---|---|---|---|---|
| EmotionML 1.0, W3C Recommendation (2014) | Full text | "Due to the lack of agreement in the community, the EmotionML specification does not preview a single default set which should apply if no set is indicated. Instead, the user MUST explicitly state the set of descriptor names used." (section 3) | N | CQ1 |
| Garbacz and Trypuz (2011, 2013), a schema in OWL for describing applied ontologies | Authors' manuscripts | On describing where the knowledge in an ontology comes from: "The role of this description is to document the ontological choices made when the ontology was developed", with "special emphasis on the philosophical assumptions and/or implications of a given ontology" (ms. p. 7) | N | CQ1 |
| | | The list of categories "may be accompanied by the list of the rejected" ones (ms. p. 9). The schema has the properties `acknowledges` and `rejects`, between an ontology and a category (ms. p. 10) | E | CQ6 |
| | | The schema has flags for what an ontology takes its domain to be, but "an ontology and its documentation may not be specific enough to determine the value" (2013, ms. p. 8) | P | CQ2 |
| Sánchez-Rada and Iglesias (2013), the Onyx vocabulary | Full text | An analysis records "the emotion model that was used to represent emotions" (p. 5), with the property `usesEmotionModel` | E | CQ1 |
| Matentzoglu et al. (2018), the MIRO guidelines | Full text | Report "[h]ow the knowledge in the ontology was gathered, sorted, verified" (D.1), and give a deprecation strategy (F.2) and a versioning policy (F.3) | N | NFR3, NFR5 |

**Related work that raises no question of its own:** Ferrario and Oltramari
(2004), Barton et al. (2018) and Guizzardi et al. (2020), who analyse mental
states.

## 4. Questions

The four middle columns count the works behind each question by the strongest
kind of support they give. The last but one says how many of them were read in
the full text or in the ontology file.

| ID | Question | Q | N | P | E | Full text | In release 0.3.0 |
|---|---|---|---|---|---|---|---|
| CQ1 | Which position does a term take on each axis, and which passage or axiom shows it? | – | 3 | 4 | 1 | 7 of 8 | CQ-M4, kept |
| CQ2 | On which axes does a term leave the position open, and did its authors say so? | – | 1 | 1 | 5 | 7 of 7 | Part of CQ-M4 and CQ-M5, now a question of its own |
| CQ3 | Which positions does OntoDesire itself take, and which axiom carries each? | – | 1 | – | 2 | 3 of 3 | CQ-M5, kept |
| CQ4 | On which axes do two terms take the same position, take different ones, or leave the comparison open? | 1 | 2 | 1 | 1 | 5 of 5 | New |
| CQ5 | Can two given positions both hold of the same desire? | – | 3 | 4 | – | 7 of 7 | New |
| CQ6 | Which theories of desire do the axioms of an ontology rule out? | – | 2 | 2 | 1 | 5 of 5 | New |
| CQ7 | Which aspects of desire does each theory treat as constitutive, and which theories share an aspect? | – | 1 | – | 1 | 2 of 2 | CQ-M1, kept |
| CQ8 | What kind of thing is a desire under each theory, and which class should someone who accepts the theory use? | 1 | 1 | – | 1 | 3 of 3 | CQ-M3, extended with the class |
| CQ9 | Which objections bear on a theory, and which theory answers them? | – | 1 | – | – | 1 of 1 | CQ-M2, kept |
| CQ10 | Whose is a given desire, and what is it about? | 1 | – | – | – | 1 of 1 | CQ-D1 asked how a desire is classified. It is replaced by CQ10, CQ11 and CQ12 |
| CQ11 | Is a given desire standing or occurrent? | – | – | – | 1 | 1 of 1 | See CQ10 |
| CQ12 | Is a given desire wanted for its own sake, as a means, or both? | – | – | – | 2 | 2 of 2 | See CQ10 |

**How strong the support is.** Three questions are asked outright by some work:
CQ4, CQ8 and CQ10. One work also asks the question behind two design decisions,
NFR1 and NFR4. The rest come from a need, a problem or an example. Four points
are weak:

- CQ9 rests on one work, about philosophy in general.
- CQ11 and CQ12 rest on examples only: works that draw the distinction, not
  works that ask for it.
- CQ7 rests on two works, neither about desire.
- Borgo and Masolo (2010) supports five requirements and is the only source of
  NFR2.

**What happened to the draft list**

| Draft requirement | Result |
|---|---|
| Declare the position of a term on each axis | Kept: CQ1 |
| Record neutrality and "not attributable" as data | Kept, as a question of its own: CQ2 |
| Every declaration names the passage that shows it | Kept, and extended to the theories: NFR3 |
| Importing the vocabulary changes nothing in the host | Kept: NFR1 |
| Find which positions exist and which theory takes each | Split: CQ7, CQ8 |
| Find the objections that bear on a theory | Kept, with weak support: CQ9 |
| Compare two terms | Kept: CQ4 |
| Find whether two positions are compatible | Kept: CQ5 |
| Get the class that each theory calls desire | Kept: CQ8, NFR4 |
| OntoDesire declares its own positions | Kept: CQ3 |
| Classify a single desire under the facets | Not supported as it stood. Replaced: CQ10 to CQ12 |
| *Not in the draft* | New: CQ6, NFR2, NFR5 |

Most of the list was kept. That is what one would expect of a list known in
advance, and it should be read with that in mind. CQ6 came from the review: it
led to checking what the axioms of the BDI Ontology exclude, and a reasoner
finds that they exclude the theory that a desire is a belief.

**No support.** No work whose text was read asks whether a desire is of first or
second order, or whether it is innate. The ontology has terms for both.

## 5. Positions against

| Position | Source | What follows |
|---|---|---|
| Philosophical differences can be set aside. "[C]ertain aspects of the underlying philosophies of each foundational ontology have been ignored, because else it would result in few or no alignments", and in practice "they are less pressing issues" | Keet and Khan (2013), p. 4 | Declaring is optional, and a difference in position is information for whoever aligns, not a veto |
| What an ontology assumes cannot simply be read off it. Local and practical factors "prevent us from straightforwardly reading metaphysical conclusions" from bio-ontologies. Lean does not reject the exercise: the factors are "things to take into account", and bio-ontologies are "a rich and untapped well of resources" | Lean (2021), ms. pp. 1, 3 and 5 | The audit records a position only when a passage or an axiom fixes it. "Not attributable" is an ordinary result |
| Ontologies are not about theories. They "typically seek to represent knowledge about the world, rather than theories about it" | Hale et al. (2020), p. 3 | Theories are individuals that people talk about. Classes for desires are in a separate module |
| Philosophical content resists formalisation. One such proposal "would be extremely difficult" to implement | Gomułka (2024), p. 3 | OntoDesire records what kind of thing each theory takes a desire to be, not the whole theory |
| Layers can do the work of a declaration, by keeping contested axioms apart | Dumontier and Villanueva-Rosales (2007) | Adopted for the theories (NFR4). It does not tell a reader which position a term takes |

## 6. Questions raised and not taken up

- What led to a desire, which process produced it, when, and which intention
  fulfils it (Zuppiroli et al.). The BDI Ontology answers these.
- What each theory predicts (Hale et al.), and which theory is better by some
  criterion (De Giorgis and Gangemi 2022). OntoDesire does not rank theories.
- Who held which view, when, and under whose influence (Pasin and Motta).

## 7. Limits

- One author is responsible for the review. The passages above are given so that
  they can be checked.
- One of the works included was read only as an abstract: Halper et al. (2023).
  Garbacz and Trypuz (2013) was read in a copy that the authors made in 2011, and not
  in the published version.
- Only the first results of each query were screened, in one language.
- Published work shows that a question matters to someone. It does not show that
  the people who would use OntoDesire ask it. No user or domain expert has been
  consulted.

## References

- Barton, A., Duncan, W. D., Toyoshima, F. and Ethier, J.-F. (2018). First steps towards an ontology of belief. *JOWO 2018*, CEUR-WS 2205.
- Biccheri, L., Ferrario, R. and Porello, D. (2020). Needs and intentionality. *FOIS 2020*, 125–139. doi:10.3233/FAIA200666
- Borgo, S. and Masolo, C. (2010). Ontological foundations of DOLCE. In *Theory and Applications of Ontology: Computer Applications*, 279–295. doi:10.1007/978-90-481-8847-5_13
- Burkhardt, F. and Schröder, M. (eds.) (2014). *Emotion Markup Language (EmotionML) 1.0*. W3C Recommendation, 22 May 2014.
- De Giorgis, S. and Gangemi, A. (2022). Exuviae: an ontology for conceptual epistemic comparison. doi:10.5281/zenodo.8091824
- De Giorgis, S. and Gangemi, A. (2024). EFO: the Emotion Frame Ontology. arXiv:2401.10751
- De Oliveira, N. J. S., Siqueira, S. W. M. and de Andrade, L. C. V. (2018). OntoMotivation: combining motivation theories. *CLEI 2018*, 344–352. doi:10.1109/CLEI.2018.00049
- Dumontier, M. and Villanueva-Rosales, N. (2007). Three-layer OWL ontology design. *WoMO 2007*, CEUR-WS 315.
- Fernández-López, M., Poveda-Villalón, M., Suárez-Figueroa, M. C. and Gómez-Pérez, A. (2019). Why are ontologies not reused across the same domain? *Journal of Web Semantics* 57, 100492. doi:10.1016/j.websem.2018.12.010
- Ferrario, R. and Oltramari, A. (2004). Towards a computational ontology of mind. *FOIS 2004*, 287–297.
- Garbacz, P. and Trypuz, R. (2011). A metaontology for ontological engineering: a philosophers' perspective. 16–27. doi:10.3233/978-1-60750-785-7-16
- Garbacz, P. and Trypuz, R. (2013). A metaontology for applied ontology. *Applied Ontology* 8(1), 1–30. doi:10.3233/AO-130120
- Gomułka, J. (2024). Wittgenstein ontology: representing the philosophical content of Wittgenstein's Nachlass. CEUR-WS 3882.
- Guizzardi, R., Carneiro, B. G., Porello, D. and Guizzardi, G. (2020). A core ontology on decision making. *ONTOBRAS 2020*, CEUR-WS 2728, 9–21.
- Hale, J. et al. (2020). An ontology-based modelling system (OBMS) for representing behaviour change theories applied to 76 theories. *Wellcome Open Research* 5, 177. doi:10.12688/wellcomeopenres.16121.1
- Halper, M. et al. (2023). Guidelines for the reuse of ontology content. *Applied Ontology* 18(1), 5–29. doi:10.3233/AO-230275
- Jiménez-Ruiz, E., Cuenca Grau, B., Horrocks, I. and Berlanga, R. (2011). Logic-based assessment of the compatibility of UMLS ontology sources. *Journal of Biomedical Semantics* 2(S1), S2. doi:10.1186/2041-1480-2-S1-S2
- Keet, C. M. and Khan, Z. C. (2013). Addressing issues in foundational ontology mediation. *KEOD 2013*, 5–16. doi:10.5220/0004518000050016
- Khan, Z. C. and Keet, C. M. (2012). ONSET: automated foundational ontology selection and explanation. *EKAW 2012*, 237–251. doi:10.1007/978-3-642-33876-2_22
- Khan, Z. C. and Keet, C. M. (2016). ROMULUS: the Repository of Ontologies for MULtiple USes populated with mediated foundational ontologies. *Journal on Data Semantics*. doi:10.1007/s13740-015-0052-1
- Lean, O. M. (2021). Are bio-ontologies metaphysical theories? *Synthese* 199, 11587–11608. doi:10.1007/s11229-021-03303-4
- López-Gil, J.-M., Gil, R. and García, R. (2016). Web ontologies to categorialy structure reality. *Frontiers in Psychology* 7, 551. doi:10.3389/fpsyg.2016.00551
- Matentzoglu, N., Malone, J., Mungall, C. and Stevens, R. (2018). MIRO: guidelines for minimum information for the reporting of an ontology. *Journal of Biomedical Semantics* 9, 6. doi:10.1186/s13326-017-0172-7
- Pasin, M. and Motta, E. (2011). Ontological requirements for annotation and navigation of philosophical resources. *Synthese* 182(2), 235–267. doi:10.1007/s11229-009-9660-3
- Poveda-Villalón, M., Fernández-Izquierdo, A., Fernández-López, M. and García-Castro, R. (2022). LOT: an industrial oriented ontology engineering framework. *Engineering Applications of Artificial Intelligence* 111, 104755. doi:10.1016/j.engappai.2022.104755
- Sánchez-Rada, J. F. and Iglesias, C. A. (2013). Onyx: describing emotions on the web of data. CEUR-WS 1096.
- Toyoshima, F., Barton, A. and Grenier, O. (2020). Foundations for an ontology of belief, desire and intention. *FOIS 2020*, 140–154. doi:10.3233/FAIA200667
- Zuppiroli, S. et al. (2026). The Belief–Desire–Intention ontology for modelling mental reality and agency. *Journal of Web Semantics* 90, 100885. doi:10.1016/j.websem.2026.100885. Read as arXiv:2511.17162.
