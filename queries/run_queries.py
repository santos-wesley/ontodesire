#!/usr/bin/env python3
"""Runs the competency questions that have a SPARQL query over the released files
and writes queries/RESULTS.txt, with the triple counts.

CQ5 and CQ6 need a reasoner: tests/run_requirements.py answers them, and compares
the answers to the questions with known ones.

Usage:  python3 queries/run_queries.py   (from the repository root)
"""
import glob
import os
import sys

import rdflib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QDIR = os.path.join(ROOT, "queries")
OUT = os.path.join(QDIR, "RESULTS.txt")

COMMITMENTS, CORE = "ontodesire-commitments.ttl", "ontodesire-core.ttl"
THEORIES, AUDIT = "ontodesire-theories.ttl", "commitments-audit.ttl"
# The questions about other ontologies need the audit file and the small module that
# it imports, as in third-party use. The others are about OntoDesire itself.
OVER = {"CQ01": [AUDIT, COMMITMENTS], "CQ02": [AUDIT, COMMITMENTS], "CQ04": [AUDIT, COMMITMENTS],
        "CQ08": [CORE, COMMITMENTS, THEORIES]}


def load(files):
    g = rdflib.Graph()
    for f in files:
        g.parse(os.path.join(ROOT, f), format="turtle")
    return g


def main():
    lines = [f"# OntoDesire query results (rdflib {rdflib.__version__})"]
    for files in ([COMMITMENTS], [CORE, COMMITMENTS], [CORE, COMMITMENTS, THEORIES], [AUDIT]):
        lines.append(f"Triples in {' + '.join(files)}: {len(load(files))}")
    for qfile in sorted(glob.glob(os.path.join(QDIR, "CQ*.rq"))):
        name = os.path.basename(qfile)
        files = OVER.get(name[:4], [CORE, COMMITMENTS])
        with open(qfile, encoding="utf-8") as fh:
            result = load(files).query(fh.read())
        lines += ["", f"== {name} (over {' + '.join(files)}) ==", " | ".join(str(v) for v in result.vars)]
        lines += [" | ".join("" if v is None else str(v) for v in row) for row in result]
    text = "\n".join(lines) + "\n"
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    sys.exit(main())
