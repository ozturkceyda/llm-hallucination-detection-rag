# Büyük Dil Modellerinde Halüsinasyon Tespiti ve RAG Destekli Bilgi Doğrulama Sistemi

Yapay Zekâ dersi grup projesi. LLM cevaplarını iddialara bölen, her iddiayı geri getirilen
kaynaklarla karşılaştıran, hatalı veya doğrulanamayan bilgileri işaretleyip kaynaklara dayanarak
düzelten agent tabanlı bir doğrulama sistemi; RAG'lı ve RAG'sız yöntemlerin deneysel karşılaştırması.

## Veri setleri
- **RAGTruth** (Deney 1, tespit): https://github.com/ParticleMedia/RAGTruth (MIT)
- **HaluEval-QA** (Deney 2, RAG'lı/RAG'sız üretim): https://github.com/RUCAIBox/HaluEval (MIT)

İndirmek için: `bash scripts/download_data.sh`

## Klasör yapısı
| Klasör | İçerik |
| --- | --- |
| `data/` | Ham veri (depoya konmaz, betikle indirilir) |
| `notebooks/` | Colab notebook'ları; yalnızca `src/` içindeki kodu çağırır |
| `src/data/` | Veri yükleme ve alt küme seçimi |
| `src/retrieval/` | Wikipedia indeksi ve geri getirici |
| `src/verification/` | İddia çıkarıcı, NLI, LLM yargıç, düzeltici |
| `src/agent/` | LangGraph hattı |
| `src/baselines/` | Temel çizgiler: B0 sözcük örtüşmesi, B1 LLM öz-değerlendirme, B2 SelfCheckGPT |
| `src/llm/` | Groq / Gemini istemcisi (önbellekli, oran sınırına dayanıklı) |
| `tests/` | Birim testleri (`python -m pytest -q`) |
| `src/evaluation/` | Metrikler ve istatistik testleri |
| `experiments/` | Deney ayarları ve sonuçlar (CSV/JSON) |
| `app/` | Streamlit demosu |
| `report/` | Rapor ve sunum grafikleri |
| `scripts/` | Yardımcı betikler (Aşama 1 veri analizi dahil) |

## Aşama 1 analizleri
```bash
bash scripts/download_data.sh
python scripts/ragtruth_halueval_stats.py data/raw   # RAGTruth + HaluEval istatistikleri
python scripts/halueval_length_baseline.py data/raw/halueval/qa_data.json   # uzunluk yanlılığı
```

## Aşama 2: Temel çizgiler

En kolay yol Colab: `notebooks/02_temel_cizgiler.ipynb` dosyasını açın ve hücreleri sırayla çalıştırın.
Komut satırından:

```bash
bash scripts/download_data.sh
python scripts/make_subsets.py                       # sabit seed'li alt kümeler (depoda hazır)
python scripts/run_baseline.py --method b0_lexical --subset experiments/subsets/ragtruth_dev.json
python scripts/run_baseline.py --method b0_lexical --subset experiments/subsets/ragtruth_test.json
python scripts/run_baseline.py --method m1_nli     --subset experiments/subsets/ragtruth_test.json   # GPU önerilir
GROQ_API_KEY=... python scripts/run_baseline.py --method b1_self_eval --provider groq --model qwen/qwen3.8-27b --reasoning-effort none --subset ...
# B2 (yerel model, küçük alt kümeler; GPU gerekir):
python scripts/run_baseline.py --method b2_selfcheck --provider local --model Qwen/Qwen2.5-3B-Instruct --samples 3 --subset experiments/subsets/ragtruth_test_small.json
python scripts/evaluate.py --methods b0_lexical m1_nli b1_self_eval b2_selfcheck
```

| Alt küme | İçerik | Kullanım |
| --- | --- | --- |
| `ragtruth_test.json` | Test'ten görev başına 200 cevap (600) | Raporlanan sonuçlar |
| `ragtruth_dev.json` | Train'den görev başına 100 cevap (300) | Yalnızca eşik seçimi |
| `halueval_qa.json` | 300 soru | Deney 2 (RAG'lı / RAG'sız üretim) |

Eşikler dev kümesinde seçilir, test kümesine o haliyle uygulanır; test sonuçlarına bakarak ayar yapılmaz.

## Kurallar
- API anahtarları koda veya notebook'a yazılmaz; Colab "Secrets" veya `.env` kullanılır.
- Her deney sabit seed ile çalışır, sonuçlar `experiments/results/` altına yazılır.
