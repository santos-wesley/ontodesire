#!/usr/bin/env bash
# Retrieves the ontologies of the benchmark and checks their hashes.
# Run from the repository root:  bash benchmark/retrieve.sh
#
# MF, MFOEM and the BDI Ontology come from audit/retrieve-sources.sh, which has to be run
# first. It takes the current release of each. If a hash differs, a newer release is
# there, and the results of the benchmark are not about it.
set -euo pipefail
DIR="benchmark/sources"
mkdir -p "$DIR"
GH="https://raw.githubusercontent.com"
# pinned to the commit that last changed each file
curl -Lsf "$GH/micheldumontier/semanticscience/36eb02dd700c79c9f39a372a8851c3cec2625fec/ontology/sio/release/sio-release.owl" -o "$DIR/sio.owl"
curl -Lsf "$GH/addiction-ssa/addiction-ontology/c43fc3cb78964c334605e50d8356d0ecebcd7305/addicto.owl" -o "$DIR/addicto.owl"
curl -Lsf "$GH/HumanBehaviourChangeProject/ontologies/aa212061030981bfa929bb3281318cacb77a9670/bcio.owl" -o "$DIR/bcio.owl"
# version 0.90-1751, 43 MB
curl -Lsf "https://www.micra.com/COSMO/COSMO.owl" -o "$DIR/cosmo.owl"
sha256sum -c benchmark/SOURCES.sha256
