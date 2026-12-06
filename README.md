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

## Kurallar
- API anahtarları koda veya notebook'a yazılmaz; Colab "Secrets" veya `.env` kullanılır.
- Her deney sabit seed ile çalışır, sonuçlar `experiments/results/` altına yazılır.
