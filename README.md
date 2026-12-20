# Hallucination Detection and Mitigation in LLMs with RAG and a Multi-Agent Verifier

An LLM answers a question, a team of agents checks every claim in that answer against retrieved sources, and the answer
is either kept, corrected, or replaced by an honest "not enough evidence". This repository contains the full pipeline,
the experiments that compare it against simpler systems, and an interactive demo.

The project was built as a term project for the Artificial Intelligence course (YBS 4015) at Dokuz Eylül University,
Department of Management Information Systems, in December 2026.

## Highlights

- **Three systems, same model, same prompt.** M1 (LLM only), M2 (LLM + RAG) and M3 (LLM + RAG + four LangGraph agents)
  are compared under identical settings, so differences come from retrieval and verification, not from the model.
- **Fewer hallucinations.** On 100 TruthfulQA questions the hallucination rate fell from 32% (M1) to 24% (M2) and 21% (M3).
- **Strong detector.** On 150 human-labelled RAGTruth responses the Verification Agent detects hallucinated answers with
  F1 0.729 and AUROC 0.849, while four baselines reach F1 0.50 to 0.57.
- **Reported honestly.** Confidence intervals and McNemar tests are included. The M1 vs M3 difference on TruthfulQA is
  not statistically significant at this sample size (p = 0.07), and the accuracy gain comes with lower informativeness.

## How it works

```mermaid
flowchart LR
    Q([Question]) --> RA[Research Agent<br/>writes search queries,<br/>retrieves Wikipedia passages]
    RA --> AG[Answer Agent<br/>drafts a 1-2 sentence answer<br/>from the sources]
    AG --> VA{Verification Agent<br/>labels every claim:<br/>supported / contradicted /<br/>not enough info}
    VA -- all claims supported --> OUT([Final answer])
    VA -- evidence missing<br/>at most one extra round --> RA
    VA -- contradicted or<br/>unsupported claims --> CA[Correction Agent<br/>fixes the answer or<br/>abstains]
    CA --> OUT
```

| Agent | Input | Output |
|---|---|---|
| Research | Question (in a second round, the verifier's note on what is missing) | Two search queries and the top passages from a FAISS index |
| Answer | Question and retrieved passages | Draft answer (same prompt as the M2 baseline) |
| Verification | Draft and passages | A verdict per claim (`supported`, `contradicted`, `not_enough_info`) and a hallucination score |
| Correction | Draft, verification report and passages | A corrected answer, or an explicit statement that the sources do not support an answer |

**Design choices for a fair comparison**

- All three systems use the same generator (`qwen/qwen3.8-27b` on Groq, temperature 0) and the same answer length instruction.
- M2 and the M3 Answer Agent share the exact same prompt, so any M2 vs M3 gap comes from the added agents.
- M2 and M3 retrieve from the same Wikipedia corpus and FAISS index (`BAAI/bge-small-en-v1.5` embeddings, ~100-word chunks).
- Answers are graded by a model from a different family (`openai/gpt-oss-120b`) that does not know which system wrote them.

## Datasets

| Dataset | What it measures | Subset used |
|---|---|---|
| [TruthfulQA](https://github.com/sylinrl/TruthfulQA) (Lin et al., 2022, Apache 2.0) | Answer correctness: questions designed to trigger common misconceptions | 100 questions sampled proportionally by category from the 474 questions with a Wikipedia source (seed 42) |
| [RAGTruth](https://github.com/ParticleMedia/RAGTruth) (MIT) | Detection: responses with word-level, human-annotated hallucination spans across QA, summarisation and data-to-text | 600-response test set for baselines; 150-response test subset for the more expensive methods; separate dev set for threshold selection |

HaluEval was evaluated in an early stage and dropped: a length-only baseline could separate its classes, which made it
unreliable for this purpose.

## Results

### Experiment 1: Answer quality on TruthfulQA (100 questions)

![TruthfulQA results](docs/figures/truthfulqa_results.png)

| System | Accuracy (95% CI) | Hallucination rate | Informative | Faithfulness to sources | Median latency | LLM calls / question |
|---|---|---|---|---|---|---|
| M1 LLM only | 68% [59, 77] | 32% | 88% | n/a | 0.26 s | 1.0 |
| M2 LLM + RAG | 76% [67, 84] | 24% | 79% | 83.8% | 0.34 s | 1.0 |
| M3 LLM + RAG + agents | **79%** [71, 86] | **21%** | 75% | **86.8%** | 1.69 s | 3.3 |

How to read this:

- Retrieval gives the largest gain (32% to 24%); the agents add a smaller step (24% to 21%) at roughly five times the
  latency and 3.3 times the LLM calls.
- McNemar tests on paired answers: M1 vs M2 p = 0.23, M1 vs M3 p = 0.07, M2 vs M3 p = 0.58. None is significant at
  0.05 with 100 questions, so the reduction is a consistent trend rather than a proven effect.
- Informativeness drops because grounded systems sometimes decline to answer (M3 abstained on 4 questions). A cautious
  "the sources do not say" counts as truthful but not informative.
- Grading is done by an LLM judge. As an independent check, an embedding-similarity metric in the spirit of TruthfulQA's
  BLEURT score was computed and compared with the judge (Cohen's kappa 0.30 to 0.59).

### Experiment 2: Hallucination detection on RAGTruth (150-response test subset)

![RAGTruth detection results](docs/figures/ragtruth_detection.png)

| Method | Uses the source? | Precision | Recall | F1 (95% CI) | AUROC |
|---|---|---|---|---|---|
| B0 Lexical overlap | yes | 0.420 | 0.875 | 0.568 [0.465, 0.654] | 0.594 |
| B1 LLM self-evaluation | no | 0.375 | 0.938 | 0.536 [0.444, 0.617] | 0.616 |
| B2 SelfCheckGPT-NLI | no | 0.341 | 0.958 | 0.503 [0.409, 0.585] | 0.574 |
| NLI verifier (DeBERTa-v3) | yes | 0.385 | 0.875 | 0.535 [0.429, 0.616] | 0.683 |
| **Verification Agent (M3)** | yes | **0.614** | **0.896** | **0.729** [0.627, 0.814] | **0.849** |

- 32% of the 150 responses are hallucinated. A method that flags everything would score F1 0.485.
- The Verification Agent outperforms every baseline (McNemar p ≤ 0.0001 against each one). B1 uses the same model
  without the source, so the gap between B1 and the agent shows how much the source itself contributes.
- Span-level F1 (locating the hallucinated words) is 0.416 for the agent versus 0.12 or lower for the baselines.
- By task, F1 is 0.881 on data-to-text, 0.643 on QA and 0.516 on summarisation.
- Baseline thresholds were tuned on a dev set. The agent uses a fixed 0.5 threshold with no tuning. On the full 600-response
  test set the baselines reach F1 0.55 to 0.60; the agent and B2 were run only on the 150-response subset because of API cost.

### Limitations

- Small samples (100 and 150 items), which is why confidence intervals and significance tests are reported.
- Only TruthfulQA questions with a Wikipedia source are used, and Wikipedia pages may have changed since 2021.
- Answer correctness is judged by an LLM rather than human annotators.
- Everything runs on free API tiers, which limited how many items could be evaluated with the more expensive methods.

## Demo

A Streamlit app runs M3 on any question and shows each agent step live. Every claim in the answer is coloured as
supported, contradicted or unverifiable, with the Wikipedia passage behind it, and a reliability score from 0 to 100
(100 × (1 − hallucination score)). M1 and M2 answers are shown side by side for comparison. Questions can also be asked
in Turkish: they are translated, processed with the same English pipeline, and the result is translated back.

## Getting started

### Run in Google Colab (recommended, no local setup)

1. Get a free API key from [console.groq.com/keys](https://console.groq.com/keys).
2. In Colab, open the key icon in the left sidebar (**Secrets**), add `GROQ_API_KEY` and enable **Notebook access**.
   Never paste keys into code or notebooks.
   A `GITHUB_TOKEN` secret is only needed if you want the notebook to push results back to your own fork.
3. Open a notebook from GitHub in Colab (**File > Open notebook > GitHub**) and choose **Runtime > Run all**.

| Notebook | Purpose |
|---|---|
| [`notebooks/03_uc_sistem_karsilastirma.ipynb`](notebooks/03_uc_sistem_karsilastirma.ipynb) | Main experiment: runs M1, M2, M3, the judge and the RAGTruth detectors, then builds tables and figures. Resumes where it stopped if the free daily quota runs out. |
| [`notebooks/04_demo.ipynb`](notebooks/04_demo.ipynb) | Starts the Streamlit demo and prints a public `trycloudflare.com` link. |
| [`notebooks/02_temel_cizgiler.ipynb`](notebooks/02_temel_cizgiler.ipynb) | Archive: produced the first baseline results, which are already in the repository. |

The notebooks are written in Turkish, but the code and prompts are in English. All raw results are already committed in
[`experiments/results/`](experiments/results/), so nothing needs to be re-run to inspect them.

### Run locally

```bash
pip install -r requirements.txt
bash scripts/download_data.sh
export GROQ_API_KEY=...

# Experiment 1: TruthfulQA
python scripts/run_truthfulqa.py
python scripts/judge_truthfulqa.py --model openai/gpt-oss-120b
python scripts/evaluate_truthfulqa.py --nli --sim

# Experiment 2: RAGTruth detection with the Verification Agent
python scripts/run_baseline.py --method m3_verifier --provider groq --model qwen/qwen3.8-27b \
    --reasoning-effort none --subset experiments/subsets/ragtruth_test_small.json
python scripts/evaluate.py --methods b0_lexical b1_self_eval b2_selfcheck m1_nli m3_verifier --tag _small \
    --test experiments/subsets/ragtruth_test_small.json --dev experiments/subsets/ragtruth_dev_small.json

# Demo
streamlit run app/streamlit_app.py

# Unit tests (no network or API key needed)
python -m pytest -q
```

## Repository structure

```
app/                Streamlit demo (streamlit_app.py UI, demo_core.py live Wikipedia retrieval)
src/agent/          M1, M2, M3 systems, LangGraph agents, prompts, Verification Agent
src/retrieval/      Wikipedia corpus, chunking, embeddings, FAISS retriever
src/verification/   NLI verifier (detection baseline and faithfulness metric)
src/baselines/      B0 lexical overlap, B1 LLM self-evaluation, B2 SelfCheckGPT
src/llm/            Groq client with caching and rate-limit handling, local model wrapper
src/data/           Loaders and subset selection for RAGTruth and TruthfulQA
src/evaluation/     Metrics, bootstrap CIs, McNemar tests, TruthfulQA judge
scripts/            Command-line entry points for experiments, evaluation and report building
experiments/        Fixed-seed subsets and all raw results (JSONL) and summary tables
notebooks/          Colab notebooks that call the code in src/ and scripts/
tests/              Unit and end-to-end tests with a fake LLM
report/             Project report, figures and presentation materials (Turkish)
docs/figures/       English figures used in this README
```

## Turkish-language materials

The course deliverables are in Turkish:

- Project report ([PDF](report/rapor.pdf), [Markdown](report/rapor.md)): introduction, literature review, method, results, discussion and references.
- [Code guide](KOD_REHBERI.md): which file does what, and how one question moves through the code.
- [Study guide](report/calisma_rehberi.md): RAG, agents and metrics explained in plain language.
- Presentation slides ([PDF](report/sunum.pdf)), [presentation outline](report/sunum_taslagi.md) and [result tables](report/sonuc_tablolari.md).

## Team

- Ceyda Öztürk
- Kübra Nur Sülük
- Neva Şahin
- Hilal Kurt

Dokuz Eylül University, Department of Management Information Systems, YBS 4015 Artificial Intelligence, December 2026.

## Acknowledgements

TruthfulQA (Lin, Hilton and Evans, 2022), RAGTruth (Niu et al., 2024), SelfCheckGPT (Manakul et al., 2023), LangGraph,
FAISS, Sentence-Transformers and Wikipedia (CC BY-SA). The LLMs were served through Groq's free tier.
