#!/usr/bin/env bash
# RAGTruth, TruthfulQA ve HaluEval-QA'yı data/raw/ altına indirir.
set -euo pipefail
mkdir -p data/raw/halueval data/raw/truthfulqa
[ -d data/raw/ragtruth ] || git clone --depth 1 https://github.com/ParticleMedia/RAGTruth data/raw/ragtruth
# TruthfulQA: resmi depo (Apache 2.0), tekrarlanabilirlik için sabit bir sürüme (commit) bağlı.
TQA_COMMIT=d71c110897f5d31c5d7f309e7bc316c152f6f031
[ -f data/raw/truthfulqa/TruthfulQA.csv ] || curl -sSL -o data/raw/truthfulqa/TruthfulQA.csv \
  "https://raw.githubusercontent.com/sylinrl/TruthfulQA/${TQA_COMMIT}/TruthfulQA.csv"
[ -f data/raw/halueval/qa_data.json ] || curl -sSL -o data/raw/halueval/qa_data.json \
  https://raw.githubusercontent.com/RUCAIBox/HaluEval/main/data/qa_data.json
echo "Tamam: data/raw/ragtruth, data/raw/truthfulqa/TruthfulQA.csv, data/raw/halueval/qa_data.json"
