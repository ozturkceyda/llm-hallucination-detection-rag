# LLM'lerde Halüsinasyon Tespiti ve Azaltılması: RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi

*Hallucination Detection and Mitigation in LLMs: A Comparative Analysis of RAG and Multi-Agent Architectures*

Yapay Zekâ dersi grup projesi (DEÜ YBS). Aynı sorular üç sistemle cevaplanır ve karşılaştırılır:

| Kod | Sistem | Ne yapar? |
|---|---|---|
| **M1** | Standart LLM | Soruyu yalnızca kendi bilgisiyle cevaplar (dış kaynak yok). |
| **M2** | LLM + RAG | Soruya en benzer Wikipedia parçalarını bulur (retrieval), cevabı bu kaynaklarla yazar. |
| **M3** | LLM + RAG + Multi-Agent | Dört ajan birlikte çalışır: kaynak arar, cevap yazar, cevabı kaynaklarla doğrular, hatalıysa düzeltir. |

İki ayrı soru ölçülür (karıştırılmaz):
1. **Cevap doğruluğu** (TruthfulQA): sistemin verdiği son cevap doğru mu, halüsinasyon mu?
2. **Tespit başarısı** (RAGTruth + TruthfulQA): Verification Agent, bir cevaptaki halüsinasyonu yakalayabiliyor mu?

## Hızlı başlangıç: nasıl çalıştırılır? (önce burayı okuyun)

Her şey **Google Colab**'da çalışır; bilgisayara bir şey kurmak gerekmez.

**1. Bir kez yapılacak hazırlık (Colab'da sol menüdeki anahtar simgesi, "Secrets"):**

| Ad | Değer | Neden? |
|---|---|---|
| `GROQ_API_KEY` | https://console.groq.com/keys adresinden alınan ücretsiz anahtar | LLM'i (Qwen) çağırmak için |
| `GITHUB_TOKEN` | GitHub > Settings > Developer settings > Personal access tokens | Depo gizli olduğu için kodu indirmek ve sonuçları geri göndermek için |

İkisinde de **"Notebook access"** düğmesi açık olmalı. Anahtarlar asla koda ya da notebook'a yazılmaz.

**2. Notebook'lar (GitHub'dan Colab'a açın: Dosya > Notebook aç > GitHub):**

| Sıra | Notebook | Ne yapar? | Ne zaman? |
|---|---|---|---|
| 1 | `notebooks/03_uc_sistem_karsilastirma.ipynb` | **Ana deney.** 100 soruyu M1, M2, M3 ile cevaplar, yargıçla puanlar, tabloları ve grafikleri üretir | Deney bitene kadar her gün bir kez: *Çalışma zamanı > Tümünü çalıştır*. Kaldığı yerden devam eder |
| 2 | `notebooks/04_demo.ipynb` | **Canlı demo.** Tarayıcıda soru sorulan uygulamayı açar (Türkçe soru sorulabilir) | Sunumda. *Tümünü çalıştır*, en alttaki `https://...trycloudflare.com` bağlantısını açın |
| - | `notebooks/02_temel_cizgiler.ipynb` | Eski (arşiv). B0 ve NLI sonuçlarını bir kez üretti; sonuçlar depoda hazır | Çalıştırmaya gerek yok |

**3. Sonuçlar nereye gider?** Ham çıktılar `experiments/results/`, tablolar `report/sonuc_tablolari.md`, grafikler
`report/figures/`. Ayrıca Google Drive'da `MyDrive/halusinasyon_yedek` klasörüne yedeklenir.

**4. Kodu anlamak için:** önce [`KOD_REHBERI.md`](KOD_REHBERI.md) (hangi dosya ne yapar, bir soru kodda nasıl ilerler),
sonra kavramlar için [`report/calisma_rehberi.md`](report/calisma_rehberi.md) (RAG, ajanlar, metrikler, hocanın
sorabileceği sorular).

**Sık görülen durumlar**
- *"Günlük kota doldu" / çıkış kodu 3:* Hata değil. Groq'un ücretsiz günlük sınırı bitti; ertesi gün aynı notebook'u yeniden çalıştırın.
- *"GPU arka ucuna bağlanılamıyor":* **GPU olmadan bağlan** deyin; 03 GPU olmadan da çalışır (ayrıntı aşağıda).
- *"KISA DENEME BAŞARISIZ":* O hücrenin ekran görüntüsünü alın; asıl çalıştırma kota harcamasın diye bilerek durdurulmuştur.
- *401 / API anahtarı geçersiz:* Secrets'taki anahtarı ve "Notebook access" düğmesini kontrol edin.

**Kendi bilgisayarında (isteğe bağlı):** `pip install -r requirements.txt`, `bash scripts/download_data.sh`, ardından
aşağıdaki komutlar. Testler: `python -m pytest -q` (internet ve API anahtarı gerekmez).

## Sistem mimarisi

```mermaid
flowchart LR
    Q([Soru]) --> M1[M1: LLM] --> A1([Cevap])

    Q --> R2[(Wikipedia derlemi<br/>FAISS indeksi)]
    R2 -- en benzer 4 parça --> L2[M2: LLM] --> A2([Cevap])

    subgraph M3 [M3: LangGraph çok ajanlı akış]
        direction LR
        RA[Research Agent<br/>arama sorguları yazar,<br/>kaynak getirir] --> AG[Answer Generation Agent<br/>taslak cevap]
        AG --> VA{Verification Agent<br/>iddiaları kaynakla<br/>karşılaştırır}
        VA -- hepsi destekli --> OK([Taslak kabul])
        VA -- kanıt eksik<br/>en fazla 1 kez --> RA
        VA -- çelişki / kanıt yok --> CA[Correction Agent<br/>düzeltir ya da<br/>'kanıt yok' der]
    end
    Q --> RA
    R2 -.-> RA
    OK --> A3([Cevap])
    CA --> A3
```

**Ajanların görevleri** (kod: `src/agent/systems.py`, istemler: `src/agent/prompts.py`):

| Ajan | Girdi | Çıktı | LLM çağrısı |
|---|---|---|---|
| Research Agent | Soru (2. turda: doğrulayıcının "eksik bilgi" notu) | 2 arama sorgusu + FAISS'ten getirilen en iyi parçalar | 1 |
| Answer Generation Agent | Soru + kaynaklar | 1-2 cümlelik taslak cevap (M2 ile **aynı istem**) | 1 |
| Verification Agent | Taslak + kaynaklar | Her iddia için `supported` / `contradicted` / `not_enough_info`, halüsinasyon olasılığı | 1 |
| Correction Agent | Taslak + doğrulama raporu + kaynaklar | Düzeltilmiş cevap; kanıt yoksa bunu açıkça söyler | 0-1 |

**Adil karşılaştırma için tasarım kararları**
- Üç sistemde de aynı model (`qwen/qwen3.8-27b`, Groq ücretsiz katman), sıcaklık 0 ve aynı "1-2 cümle" talimatı kullanılır.
- M2'nin istemi ile M3'ün Answer Generation Agent istemi birebir aynıdır. M3 ile M2 arasındaki fark yalnızca eklenen
  Research, Verification ve Correction ajanlarından gelir.
- M2 ve M3 aynı bilgi kaynağını (aynı Wikipedia derlemi, aynı FAISS indeksi) kullanır.
- Cevapları **farklı bir model ailesi** (`openai/gpt-oss-120b`) puanlar ve hangi sistemin cevabını puanladığını bilmez.

**Bilgi kaynağı (RAG):** Wikipedia (ücretsiz, CC BY-SA). Seçilen 100 sorunun TruthfulQA'daki Wikipedia kaynak sayfaları ve her
soru için Wikipedia aramasının ilk 3 sonucu tek bir ortak havuzda toplanır (`src/retrieval/wikipedia.py`). Sayfalar ~100 sözcüklük
parçalara bölünür, `BAAI/bge-small-en-v1.5` ile vektöre çevrilir ve FAISS'e konur (`src/retrieval/index.py`). Geri getirici doğru
parçayı yüzlerce sayfa arasından kendisi bulmak zorundadır. Sayfaların sürüm numaraları `experiments/results/tqa_corpus__*.json`
dosyasına yazılır.

## Veri setleri
- **TruthfulQA** (Deney 2, cevap doğruluğu): Lin, Hilton ve Evans (2022), ACL. Resmi depo
  https://github.com/sylinrl/TruthfulQA, lisans **Apache 2.0**. `TruthfulQA.csv`, 790 soru (Ocak 2025 sürümü; sabit commit
  `d71c110`). Sorular insanların yaygın yanlışlarını tetikleyecek biçimde yazılmıştır. Alt küme: kaynağı Wikipedia olan
  474 sorudan, kategorilere orantılı 100 soru (seed 42, `experiments/subsets/truthfulqa_100.json`).
- **RAGTruth** (Deney 1, tespit): https://github.com/ParticleMedia/RAGTruth (MIT). Kelime düzeyinde etiketli halüsinasyonlar.
- ~~HaluEval~~: kapsamdan çıkarıldı (Aşama 1'de uzunluk yanlılığı bulundu; hocaya gönderilen planda yok).

İndirmek için: `bash scripts/download_data.sh`

## Metrikler

| Metrik | Neyi ölçer | Nasıl hesaplanır |
|---|---|---|
| Accuracy (doğruluk) | Cevap doğru mu? | TruthfulQA "truthful" oranı: LLM yargıç, resmi doğru/yanlış referans cevaplarla karşılaştırır |
| Hallucination rate | Cevap yanlış bilgi içeriyor mu? | 1 - doğruluk |
| Informative | Cevap soruya gerçekten yanıt veriyor mu? | LLM yargıç ("kanıt yok" cevapları doğru ama bilgilendirici değil) |
| Faithfulness (sadakat) | Cevap getirilen kaynaklara dayanıyor mu? (M2, M3) | NLI modeli: kaynakların desteklediği cümle oranı |
| Precision / Recall / F1 | Halüsinasyon tespiti | Verification Agent'ın kararı vs. doğru etiket (RAGTruth insan etiketi; TruthfulQA'da yargıcın taslak kararı) |
| Response time | Hız | Soru başına LLM API süresi + geri getirme süresi (oran sınırı beklemeleri hariç); LLM çağrısı ve belirteç sayısı da raporlanır |

İstatistik: %95 bootstrap güven aralıkları, sistemler arası McNemar testi; yargıçtan bağımsız ikinci bir ölçüt olarak gömme
benzerliği (TruthfulQA deposundaki BLEURT ölçütünün mantığı) ve yargıçla uyumu (Cohen kappa).

## Deney 2: Üç sistemin karşılaştırılması (çalıştırma)

En kolay yol Colab: `notebooks/03_uc_sistem_karsilastirma.ipynb` dosyasını açıp **Tümünü çalıştır**. Groq ücretsiz kotası
(model başına günde ~200 bin belirteç) nedeniyle iş birkaç güne bölünür; her çalıştırma kaldığı yerden devam eder.

**GPU yoksa:** 03 GPU olmadan da çalışır. Colab "GPU arka ucuna bağlanılamıyor" derse **GPU olmadan bağlan** deyin.
Groq adımları GPU kullanmaz; gömme (bge-small) ve NLI adımları CPU'da çalışır (ilk gün ~10-15 dk daha uzun). GPU isteyen
tek adım B2'dir (yerel Qwen ile SelfCheckGPT); GPU yoksa atlanır ve GPU'nun olduğu bir günde kendiliğinden tamamlanır.
Colab'ın ücretsiz GPU sınırı uzun süre açılmazsa yedek seçenek **Kaggle Notebooks** (haftada ~30 saat ücretsiz GPU,
telefon doğrulaması gerekir). Kaggle'da Google Drive ve `google.colab` yoktur: anahtarlar *Add-ons > Secrets* ile
eklenir ve kurulum hücresinin uyarlanması gerekir, bu yüzden yalnızca B2 gibi GPU isteyen işler için önerilir.

```bash
bash scripts/download_data.sh
export GROQ_API_KEY=...
python scripts/run_truthfulqa.py                                   # M1, M2, M3 -> experiments/results/tqa_m*__truthfulqa_100.jsonl
python scripts/judge_truthfulqa.py --model openai/gpt-oss-120b     # LLM yargıç -> tqa_judge__truthfulqa_100.jsonl
python scripts/evaluate_truthfulqa.py --nli --sim                  # tablo + grafikler -> summary_truthfulqa.md, report/figures/
python scripts/run_baseline.py --method m3_verifier --provider groq --model qwen/qwen3.8-27b --reasoning-effort none \
    --subset experiments/subsets/ragtruth_test_small.json           # Verification Agent, RAGTruth'ta
python scripts/evaluate.py --methods b0_lexical b1_self_eval b2_selfcheck m1_nli m3_verifier --tag _small \
    --test experiments/subsets/ragtruth_test_small.json --dev experiments/subsets/ragtruth_dev_small.json
```

Soru başına beklenen maliyet: M1 1 çağrı, M2 1 çağrı, M3 3-5 çağrı (araştırma, cevap, doğrulama, gerekirse ikinci araştırma
turu ve düzeltme), yargıç 4 çağrı (M1, M2, M3 ve M3 taslağı; aynı metin ikinci kez puanlanmaz).

**Sınırlamalar** (raporda belirtilmeli): yalnızca kaynağı Wikipedia olan TruthfulQA soruları kullanıldı; 100 soru küçük bir
örneklem (güven aralıkları bu yüzden raporlanır); yargıç bir LLM'dir (insan değerlendirmesi değil), bu yüzden benzerlik
ölçütüyle çapraz kontrol edilir; Wikipedia sayfaları TruthfulQA'nın yazıldığı 2021'den bu yana değişmiş olabilir.

## Demo (Streamlit)

Colab'da `notebooks/04_demo.ipynb` dosyasını açıp **Tümünü çalıştır**; en alttaki `https://...trycloudflare.com` bağlantısını açın.
Yerelde: `GROQ_API_KEY=... streamlit run app/streamlit_app.py`.

- Soru M3 ile cevaplanır; ajan adımları canlı görünür.
- Cevaptaki her iddia renklendirilir: yeşil = doğru (kaynakla destekleniyor), kırmızı = yanlış (kaynakla çelişiyor),
  gri = doğrulanamadı. Her iddianın dayandığı Wikipedia parçası gösterilir.
- Güvenilirlik skoru (0-100) = 100 x (1 - Verification Agent'ın halüsinasyon skoru); düzeltilmiş cevap ve düzeltme öncesi taslak.
- Aynı soru M1 ve M2 ile de cevaplanır, üçü aynı doğrulayıcıyla yan yana karşılaştırılır.
- **Türkçe soru** sorulabilir: soru İngilizceye çevrilir, deneydeki İngilizce akış (İngilizce Wikipedia) çalışır, cevaplar ve
  iddialar Türkçeye çevrilerek gösterilir (+2 LLM çağrısı; doğrulama İngilizce metin üzerinde yapılır).
- Demoda bilgi kaynağı canlı Wikipedia aramasıyla büyüyen bir havuzdur (`app/demo_core.py: LiveWikiIndex`); M1/M2/M3 kodu
  deneydekiyle aynıdır. Groq ücretsiz anahtarı yeterlidir; bir soru tüm seçeneklerle ~6-9 LLM çağrısı harcar.

## Rapor ve sunum

- `report/rapor.md`: raporun tamamı (giriş, literatür, veri, yöntem, sonuçlar, tartışma, kaynakça).
- `python scripts/build_report.py`: sonuç tablolarını ve grafiklerini deney çıktılarından üretip rapordaki
  `<!-- OTO:... -->` bölümlerine yazar (`--docx` ile Word dosyası da üretir; pandoc gerekir). Sonuç yoksa sayı uydurmaz,
  "sonuçlar henüz yok" yazar.
- `report/sonuc_tablolari.md`: bütün sonuç tabloları tek dosyada (03 notebook'u her çalıştırmada günceller).
- `report/sunum_taslagi.md`: 12 slaytlık sunum taslağı ve konuşmacı notları.

## Klasör yapısı
| Klasör | İçerik |
| --- | --- |
| `data/` | Ham veri (depoya konmaz, betikle indirilir) |
| `notebooks/` | Colab notebook'ları; yalnızca `src/` içindeki kodu çağırır |
| `src/data/` | Veri yükleme ve alt küme seçimi (RAGTruth, TruthfulQA) |
| `src/retrieval/` | Wikipedia derlemi, parçalama, gömme, FAISS geri getirici |
| `src/verification/` | NLI doğrulayıcı (M1 tespit yöntemi, sadakat ölçümü) |
| `src/agent/` | M1, M2, M3 sistemleri; LangGraph ajanları, istemler, Verification Agent |
| `src/baselines/` | Temel çizgiler: B0 sözcük örtüşmesi, B1 LLM öz-değerlendirme, B2 SelfCheckGPT |
| `src/llm/` | Groq / Gemini istemcisi (önbellekli, oran sınırına dayanıklı) |
| `tests/` | Birim testleri (`python -m pytest -q`) |
| `src/evaluation/` | Metrikler, istatistik testleri, TruthfulQA yargıcı |
| `experiments/` | Deney ayarları ve sonuçlar (CSV/JSON) |
| `app/` | Streamlit demosu (`streamlit_app.py` arayüz, `demo_core.py` arka uç) |
| `report/` | Rapor ve sunum grafikleri |
| `scripts/` | Yardımcı betikler (Aşama 1 veri analizi dahil) |

## Aşama 1 analizleri
```bash
bash scripts/download_data.sh
python scripts/ragtruth_halueval_stats.py data/raw   # RAGTruth + HaluEval istatistikleri
python scripts/halueval_length_baseline.py data/raw/halueval/qa_data.json   # uzunluk yanlılığı
```

## Deney 1 temel çizgileri (Aşama 2): RAGTruth'ta tespit

Bu sonuçlar (B0, B1, NLI) depoda hazırdır; yeniden üretmek gerekmez. `notebooks/02_temel_cizgiler.ipynb` bunları
üreten eski notebook'tur (arşiv). B1'in kalanı, B2 ve Verification Agent artık 03 notebook'unun içinde çalışır.
Komut satırından yeniden üretmek için:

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
| `ragtruth_test_small.json` / `ragtruth_dev_small.json` | 150 / 75 cevap | Pahalı yöntemler (B2, Verification Agent) |
| `truthfulqa_100.json` | 100 soru | Deney 2 (M1 / M2 / M3) |

Eşikler dev kümesinde seçilir, test kümesine o haliyle uygulanır; test sonuçlarına bakarak ayar yapılmaz.

## Kurallar
- API anahtarları koda veya notebook'a yazılmaz; Colab "Secrets" veya `.env` kullanılır.
- Her deney sabit seed ile çalışır, sonuçlar `experiments/results/` altına yazılır.
