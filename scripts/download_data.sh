#!/usr/bin/env bash
# RAGTruth ve HaluEval-QA'yı data/raw/ altına indirir.
set -euo pipefail
mkdir -p data/raw/halueval
[ -d data/raw/ragtruth ] || git clone --depth 1 https://github.com/ParticleMedia/RAGTruth data/raw/ragtruth
curl -sSL -o data/raw/halueval/qa_data.json \
  https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/data/qa_data.json
echo "Tamam: data/raw/ragtruth ve data/raw/halueval/qa_data.json"
