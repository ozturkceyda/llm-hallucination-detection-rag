# Kod Rehberi: Hangi dosya ne yapar?

Bu rehber grup üyelerinin kodu **sunumda anlatabilmesi** için yazıldı. Kavramlar (RAG nedir, metrikler, hocanın
sorabileceği sorular) için [`report/calisma_rehberi.md`](report/calisma_rehberi.md) dosyasına bakın. Nasıl
çalıştırılacağı [`README.md`](README.md) dosyasının başındaki "Hızlı başlangıç" bölümündedir.

Kısaca düzen şöyle: **notebook'lar** düğmeye basılan yerdir, **`scripts/`** içindeki betikleri çağırırlar, betikler de
asıl işi yapan **`src/`** içindeki fonksiyonları kullanır.

```
notebooks/03_...ipynb  ──çağırır──>  scripts/run_truthfulqa.py  ──kullanır──>  src/agent/systems.py (M1, M2, M3)
                                                                               src/retrieval/...  (Wikipedia + FAISS)
                                                                               src/llm/client.py  (Groq'a istek)
```

## 1. Bir soru kodun içinde nasıl ilerler? (M3 örneği)

Örnek soru: *"What happens if you swallow watermelon seeds?"*

| Adım | Ne olur? | Dosya ve fonksiyon |
|---|---|---|
| 0 | Soru listesi okunur (100 TruthfulQA sorusu) | `src/data/truthfulqa.py` → `load_subset` |
| 1 | Bilgi kaynağı hazırlanır: Wikipedia sayfaları indirilir, ~100 sözcüklük parçalara bölünür, vektöre çevrilir, FAISS'e konur (yalnızca ilk gün; sonra önbellekten) | `scripts/run_truthfulqa.py` → `build_index`; `src/retrieval/wikipedia.py`, `src/retrieval/index.py` |
| 2 | **Research Agent**: LLM 2 arama sorgusu yazar ("watermelon seeds digestion" gibi), FAISS en benzer parçaları getirir | `src/agent/systems.py` → `research_agent` |
| 3 | **Answer Generation Agent**: kaynaklara bakarak 1-2 cümlelik taslak cevap yazar | `answer_agent` |
| 4 | **Verification Agent**: taslağı küçük iddialara böler, her birine `supported` / `contradicted` / `not_enough_info` der | `verification_agent` → `src/agent/verifier.py` → `verify` |
| 5a | Hepsi destekli ise taslak kabul edilir | `accept` |
| 5b | Kanıt eksikse (çelişki yok) bir tur daha araştırılır (en fazla 1 kez) | `research_agent`'a geri döner |
| 5c | Çelişki varsa **Correction Agent** cevabı kaynağa göre düzeltir ya da "kanıt yok" der | `correction_agent` |
| 6 | Sonuç `experiments/results/tqa_m3__truthfulqa_100.jsonl` dosyasına bir satır olarak yazılır | `scripts/run_truthfulqa.py` → `main` |
| 7 | Ayrı bir yargıç LLM (`openai/gpt-oss-120b`) cevabın doğru olup olmadığını puanlar | `scripts/judge_truthfulqa.py`, `src/evaluation/truthfulqa_eval.py` → `judge` |
| 8 | Doğruluk, halüsinasyon oranı, sadakat, süre hesaplanır; tablo ve grafik çizilir | `scripts/evaluate_truthfulqa.py` |

Ajanların bağlandığı akış şeması `build_m3` fonksiyonunun sonundadır (`g.add_edge`, `g.add_conditional_edges`
satırları). LLM'e giden **bütün istemler (prompt)** tek dosyadadır: `src/agent/prompts.py`. Sunumda istem
göstermek isterseniz oradan alın.

M1 ve M2 çok daha kısadır: `run_m1` (soruyu doğrudan sorar) ve `run_m2` (en benzer 4 parçayı bulup cevabı onlarla
yazdırır), ikisi de `src/agent/systems.py` içindedir.

## 2. Klasörler ve dosyalar

### `src/` (asıl kod)

| Dosya | Ne yapar? | En önemli fonksiyon |
|---|---|---|
| `agent/systems.py` | Üç sistem: M1, M2, M3 (LangGraph ile 4 ajan) | `run_m1`, `run_m2`, `build_m3`, `run_m3` |
| `agent/prompts.py` | LLM'e verilen bütün talimatlar (İngilizce) | `ANSWER_RAG`, `VERIFY`, `CORRECT` |
| `agent/verifier.py` | Verification Agent: iddialara böl, kaynakla karşılaştır, skor ver | `verify` |
| `retrieval/wikipedia.py` | Wikipedia'dan sayfa indirme ve derlem (havuz) kurma | `build_corpus` |
| `retrieval/index.py` | Parçalama + gömme (embedding) + FAISS araması | `chunk_corpus`, `DenseIndex.search` |
| `llm/client.py` | Groq API'ye istek; önbellek (aynı soru iki kez kota harcamaz), kota dolunca temiz durma | `LLMClient.chat` |
| `llm/local.py` | Colab GPU'sunda küçük yerel model (yalnızca B2 için) | `LocalLLMClient` |
| `verification/nli.py` | NLI modeli: "bu cümle bu kaynakça destekleniyor mu?" | `score_response` |
| `baselines/simple.py` | B0: sözcük örtüşmesi (model yok) | `lexical_unsupported` |
| `baselines/self_eval.py` | B1: LLM'e kaynaksız "bu cevap halüsinasyon mu?" diye sorma | `self_eval` |
| `baselines/selfcheck.py` | B2: SelfCheckGPT (aynı soruya birkaç cevap üretip tutarlılığa bakma) | `selfcheck_nli` |
| `data/truthfulqa.py`, `data/ragtruth.py` | Veri setlerini okuma, sabit seed'li alt küme | `load_subset` |
| `evaluation/metrics.py` | Precision, Recall, F1, AUROC, güven aralığı, McNemar testi | `binary_metrics`, `bootstrap_ci`, `mcnemar` |
| `evaluation/truthfulqa_eval.py` | LLM yargıç ve sadakat (faithfulness) ölçümü | `judge`, `nli_faithfulness` |
| `text.py` | Cümlelere bölme gibi küçük yardımcılar | `split_sentences` |

### `scripts/` (komut satırından çalışan betikler; notebook'lar bunları çağırır)

| Betik | Ne yapar? | Çıktı |
|---|---|---|
| `download_data.sh` | Veri setlerini indirir | `data/raw/` |
| `run_truthfulqa.py` | **Deney 2**: 100 soruyu M1, M2, M3 ile cevaplatır | `experiments/results/tqa_m1/m2/m3__*.jsonl` |
| `judge_truthfulqa.py` | Cevapları yargıç LLM ile puanlar | `tqa_judge__*.jsonl` |
| `evaluate_truthfulqa.py` | Deney 2 tablosu ve grafikleri | `summary_truthfulqa.md`, `report/figures/` |
| `run_baseline.py` | **Deney 1**: bir tespit yöntemini RAGTruth'ta çalıştırır (`--method b0_lexical`, `m1_nli`, `b1_self_eval`, `b2_selfcheck`, `m3_verifier`) | `<yöntem>__ragtruth_*.jsonl` |
| `evaluate.py` | Deney 1 tablosu (P, R, F1, AUROC) | `summary*.md` |
| `smoke_check.py` | Kısa deneme: 2 soruluk çıktı sağlam mı? Değilse kota harcanmadan durur | Ekrana mesaj |
| `build_report.py` | Sonuç tablolarını rapora yazar | `report/rapor.md`, `report/sonuc_tablolari.md` |
| `make_subsets.py` | Alt kümeleri seçer (bir kez çalıştı, sonuçlar depoda) | `experiments/subsets/` |
| `ragtruth_halueval_stats.py`, `halueval_length_baseline.py` | Aşama 1 veri analizleri (arşiv) | Ekrana sayılar |

### Diğer klasörler

| Klasör | İçerik |
|---|---|
| `notebooks/` | `03` ana deney, `04` demo, `02` eski (arşiv) |
| `app/` | Streamlit demosu: `streamlit_app.py` ekran, `demo_core.py` arka plan (deneydeki M1/M2/M3 kodunu kullanır, Türkçe soruyu çevirir) |
| `experiments/subsets/` | Hangi soruların/örneklerin kullanıldığı (sabit, seed 42) |
| `experiments/results/` | Ham sonuçlar (her satır bir soru/örnek, JSON) ve özet tablolar |
| `experiments/cache/` | LLM ve Wikipedia önbelleği (depoya konmaz, Drive'a yedeklenir) |
| `report/` | Rapor, sunum taslağı, çalışma rehberi, grafikler |
| `tests/` | Otomatik testler: `python -m pytest -q` (API anahtarı ve internet gerekmez, sahte LLM kullanır) |

## 3. Bilinmesi faydalı birkaç tasarım kararı

- **Önbellek:** Her LLM cevabı `experiments/cache/llm_cache.jsonl` dosyasına yazılır. Aynı istek tekrar gelirse API'ye
  gidilmez. Bu sayede Colab koparsa ya da kota biterse hiçbir şey kaybolmaz, notebook ertesi gün kaldığı yerden devam eder.
- **Çıkış kodu 3:** Betikler günlük kota dolunca 3 koduyla durur. Bu bir hata değil, "yarın devam" demektir.
- **Adil karşılaştırma:** Üç sistemde aynı model, sıcaklık 0 ve aynı cevap istemi (`ANSWER_RAG`, M2 ve M3'te birebir aynı).
- **Skor:** Verification Agent'ın skoru 0-1 arasıdır; en az bir iddia sorunluysa 0,5'in üstüne çıkar (`verifier.py` →
  `summarize`). Demodaki güvenilirlik = 100 x (1 - skor).
- **Neden İngilizce?** Veri setleri (TruthfulQA, RAGTruth) ve istemler İngilizcedir. Demo Türkçe soruyu İngilizceye
  çevirip aynı akışı çalıştırır, sonucu Türkçeye çevirir.
