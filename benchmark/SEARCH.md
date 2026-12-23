# Which ontologies have a term for desire: the search

Done on 2026-12-23. The hits and the reason for each decision are in
[search-hits.tsv](search-hits.tsv).

## Registries

**Ontology Lookup Service (OLS4).** One query for each word, up to the last page of the
results, in the labels and synonyms of classes, properties and individuals:

```
https://www.ebi.ac.uk/ols4/api/search?q=<word>&type=class,property,individual&rows=300&start=0&queryFields=label,synonym
```

Words: *desire, desires, want, wanting, craving, wish, yearning, urge, motivational
state, conative, pro-attitude*. The queries gave 1,330 different terms.

Two filters followed. The label has to contain one of the words, or a form of it
(*desired*, *wishful*). Clinical, chemical and place-name terminologies are left out:
MedGen, SNOMED CT, MeSH, NCBITaxon, NCIt, LOINC, UMLS, HRA, BTO, EFO, CLO, UniProt, OMIT,
GSSO, ICD-10, ICD-11, DRON, ChEBI, RxNorm, Mondo, HGNC, VTO and GAZ. A term that another
ontology reuses from one of them stays. That gave 58 terms.

**Linked Open Vocabularies (LOV).** Its SPARQL endpoint,
`https://lov.linkeddata.es/dataset/lov/sparql`, with the same words, in `rdfs:label` and
`skos:prefLabel`. That gave four labels.

## Upper ontologies

The registries hardly cover them, so the files were searched for *desir* and *want*.

| Result | Files |
|---|---|
| A class or a relation for desire | COSMO 0.90-1751, Extended DnS 397, ModalDescriptions, SUMO (Merge.kif) |
| None | BFO, DOLCE-Lite, DUL, GFO, gUFO, and three modules of the Common Core Ontologies (agents, events, information entities) |
| Not checked | YAMATO, OpenCyc, PROTON |

## Limits

- The BDI Ontology is in neither registry. It was already in the audit of release 0.3.0.
  Other ontologies that are only in repositories or in articles will be missing too.
- The search looks at labels. A term for desire with another name is not found.
- One person made the decisions.
