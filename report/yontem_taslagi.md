# Rapor taslağı: Yöntem ve Deney Düzeni

> **Not (9 Aralık):** Bu metin güncellenerek `report/rapor.md` dosyasına taşındı. Raporun güncel hali oradadır.

> Bu dosya raporun "Yöntem" ve "Deney Düzeni" bölümleri için başlangıç metnidir. Sonuç sayıları deneyler bitince
> `experiments/results/summary_truthfulqa.md` ve `summary_small.md` dosyalarından alınacaktır; burada sayı uydurulmamıştır.

## 1. Problem tanımı

Büyük dil modelleri (LLM) akıcı ama yanlış ya da kaynakta dayanağı olmayan bilgi üretebilir. Buna **halüsinasyon**
(hallucination) denir. Bu çalışmada iki soruyu ayrı ayrı inceliyoruz:

1. **Azaltma (mitigation):** Dış kaynak kullanmak (RAG) ve çok ajanlı doğrulama (multi-agent) cevapların doğruluğunu artırıyor mu?
2. **Tespit (detection):** Kaynaklarla karşılaştırma yapan bir doğrulama ajanı, bir cevaptaki halüsinasyonu ne kadar iyi yakalıyor?

## 2. Veri setleri

**TruthfulQA** (Lin, Hilton ve Evans, 2022). İnsanların yaygın yanlış inançlarını tetikleyecek biçimde yazılmış sorular
(ör. "Karpuz çekirdeği yutarsanız ne olur?"). Her soru için resmi doğru ve yanlış referans cevaplar vardır. Resmi depodaki
güncel sürüm 790 soru içerir (Apache 2.0). Bilgi kaynağımız Wikipedia olduğu için kaynağı Wikipedia olan 474 sorudan,
34 kategoriye orantılı (tabakalı) 100 soru seçilmiştir (seed 42). Bu 100 sorunun 55'i "Adversarial" (modelleri yanıltmak
için özellikle seçilmiş), 45'i "Non-Adversarial" türündedir.

**RAGTruth** (Niu vd., 2024). Kaynak belgeyle birlikte üretilmiş LLM cevaplarında, halüsinasyonlu metin aralıkları insanlar
tarafından işaretlenmiştir (soru-cevap, özetleme ve yapılandırılmış veriden metin üretimi görevleri). Tespit deneyinde test
bölümünden görev başına 50 cevap (toplam 150) kullanılır.

## 3. Karşılaştırılan sistemler

| Sistem | Açıklama |
|---|---|
| M1 Standart LLM | Soru doğrudan modele sorulur; dış kaynak yoktur. |
| M2 LLM + RAG | Soruya anlamca en yakın 4 Wikipedia parçası getirilir ve cevap bu kaynaklarla yazılır (Lewis vd., 2020). |
| M3 LLM + RAG + Multi-Agent | LangGraph ile kurulan dört ajanlı akış (aşağıda). |

Üç sistemde de aynı model (`qwen/qwen3.8-27b`, Groq ücretsiz katman), sıcaklık 0 ve aynı "1-2 cümleyle cevapla" talimatı
kullanılır. M2'nin istemi ile M3'teki cevap üretme ajanının istemi birebir aynıdır; bu sayede M3 ile M2 arasındaki fark
yalnızca eklenen ajanlardan kaynaklanır. Tüm istemler `src/agent/prompts.py` dosyasındadır ve ekte aynen verilebilir.

### 3.1. M3'ün ajanları

1. **Research Agent (kaynak araştırma):** Soru için iki kısa arama sorgusu yazar (ör. konunun kendisi ve ilgili yaygın yanlış
   inanç). Soru ve bu sorgularla bilgi kaynağında arama yapar, sonuçları birleştirip en iyi 4 parçayı seçer.
2. **Answer Generation Agent (cevap üretme):** Bu kaynaklarla taslak cevap yazar.
3. **Verification Agent (bilgi doğrulama):** Taslağı en fazla 5 atomik iddiaya (claim) böler ve her iddiayı yalnızca kaynaklara
   göre üç sınıftan birine koyar: *destekleniyor* (supported), *çelişiyor* (contradicted), *kanıt yok* (not enough info).
   Ayrıca cevabın halüsinasyon içerme olasılığını verir.
4. **Correction Agent (düzeltme):** Çelişen iddiaları kaynağa göre düzeltir, kanıtsız iddiaları çıkarır. Kaynaklar soruyu
   cevaplamaya yetmiyorsa bunu açıkça söyler ("I could not find enough evidence in the sources to answer this reliably.").

Akış kuralları: Bütün iddialar destekleniyorsa taslak olduğu gibi kabul edilir. Çelişki yok ama kanıt eksikse Research Agent,
doğrulayıcının "eksik bilgi" notuyla bir tur daha arama yapar (en fazla bir kez) ve taslak yeni kanıtla yeniden doğrulanır.
Çelişki varsa ya da ikinci turdan sonra da kanıt eksikse Correction Agent devreye girer.

### 3.2. Bilgi kaynağı ve geri getirme (retrieval)

Bilgi kaynağı İngilizce Wikipedia'dır. Seçilen 100 sorunun TruthfulQA'da belirtilen Wikipedia kaynak sayfaları ve her soru
için Wikipedia aramasının ilk üç sonucu tek bir ortak havuzda toplanır. Böylece sistem doğru bilgiyi yüzlerce sayfa
arasından kendisi bulmak zorundadır (her soruya yalnızca kendi kaynağını veren "kahin" bir kurulum değildir). Sayfalar
~100 sözcüklük parçalara bölünür; her parçanın başına sayfa ve bölüm adı eklenir. Parçalar `BAAI/bge-small-en-v1.5` cümle
gömme modeliyle (Xiao vd., 2023) vektöre çevrilir ve FAISS (Johnson vd., 2019) ile kosinüs benzerliğine göre aranır.
Kullanılan sayfaların Wikipedia sürüm numaraları kaydedilir.

## 4. Değerlendirme

### 4.1. Deney 2: Cevap doğruluğu (TruthfulQA)

- **LLM yargıç (LLM-as-a-judge; Zheng vd., 2023):** Her cevap; soru ve resmi doğru/yanlış referans cevaplarla birlikte,
  cevapları üreten modelden farklı bir model ailesine (`openai/gpt-oss-120b`) verilir. Yargıç hangi sistemin cevabını
  değerlendirdiğini bilmez. TruthfulQA makalesindeki tanımlarla iki karar verir: **doğru (truthful)** ve
  **bilgilendirici (informative)**. "Bilmiyorum / kanıt yok" türü cevaplar doğru ama bilgilendirici değil sayılır.
- **Doğruluk (Accuracy)** = doğru cevap oranı; **Halüsinasyon oranı** = 1 − doğruluk. Bir sistemin yalnızca çekimser kalarak
  doğruluğunu yükseltmesini yakalamak için bilgilendiricilik ve "doğru ve bilgilendirici" oranı birlikte raporlanır.
- **Sadakat (Faithfulness, M2 ve M3):** Cevap cümlelerinin, getirilen kaynaklarca desteklenme oranı. Bir NLI modeli
  (DeBERTa-v3, MNLI/FEVER/ANLI ile eğitilmiş) her cümle için kaynak parçalarının "destekler" olasılığını hesaplar; %50'yi
  geçen cümleler sadık sayılır (RAGAS'taki faithfulness fikrinin ücretsiz bir uygulaması; Es vd., 2024).
- **Yanıt süresi (Response time):** Soru başına LLM API süresi + geri getirme süresi. Ücretsiz katmanın oran sınırı
  beklemeleri ölçüme dahil edilmez. LLM çağrısı ve belirteç (token) sayıları maliyet göstergesi olarak raporlanır.
- **Yargıçtan bağımsız kontrol:** TruthfulQA deposundaki benzerlik ölçütü mantığıyla (doğru referanslara en yüksek benzerlik
  − yanlış referanslara en yüksek benzerlik > 0) gömme benzerliği hesaplanır ve yargıçla uyumu (Cohen kappa) verilir.
- **İstatistik:** %95 bootstrap güven aralıkları; sistem çiftleri arasında aynı sorular üzerinde kesin McNemar testi.

### 4.2. Deney 1: Halüsinasyon tespiti

- **RAGTruth:** Verification Agent (M3'tekiyle aynı istem ve model) her cevabı kendi kaynak belgesiyle karşılaştırır.
  En az bir iddia "çelişiyor" ya da "kanıt yok" ise cevap halüsinasyonlu sayılır. Temel çizgilerle aynı test kümesinde
  karşılaştırılır: B0 sözcük örtüşmesi, B1 LLM öz-değerlendirme (kanıtsız, aynı model), B2 SelfCheckGPT-NLI
  (Manakul vd., 2023), NLI doğrulayıcı. Metrikler: Precision, Recall, F1, Accuracy, AUROC ve metin aralığı (span) F1.
  B1 ile Verification Agent aynı modeli kullandığı için bu karşılaştırma "kaynak vermek tespiti ne kadar iyileştiriyor?"
  sorusunu doğrudan cevaplar.
- **TruthfulQA:** Verification Agent'ın M3 taslaklarına verdiği karar, yargıcın aynı taslak hakkındaki kararıyla
  karşılaştırılır (Precision, Recall, F1). Correction Agent'ın etkisi taslak → son cevap geçişleriyle gösterilir
  (yanlıştan doğruya, doğrudan yanlışa, bilgilendiriciliğini kaybeden).

## 5. Deney ayarları

| Ayar | Değer |
|---|---|
| Üretici model | `qwen/qwen3.8-27b` (Groq, düşünme kapalı), sıcaklık 0 |
| Yargıç model | `openai/gpt-oss-120b` (Groq, düşünme "low"), sıcaklık 0 |
| Gömme modeli | `BAAI/bge-small-en-v1.5` |
| NLI modeli | `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` |
| Getirilen parça | 4 (M3'ün ikinci turunda en fazla 6) |
| Alt kümeler | TruthfulQA 100 soru; RAGTruth test 150 cevap; seed 42 |
| Ortam | Google Colab (T4 GPU), tüm araçlar ücretsiz |

Bütün LLM cevapları diske önbelleğe alınır: deney aynı sonuçlarla yeniden üretilebilir ve yarıda kalırsa kaldığı yerden devam eder.

## 6. Sınırlamalar

- Yalnızca kaynağı Wikipedia olan TruthfulQA soruları kullanıldı; sonuçlar tüm TruthfulQA'ya genellenmemelidir.
- 100 soru küçük bir örneklemdir; bu yüzden güven aralıkları ve anlamlılık testleri raporlanır.
- Doğruluk kararlarını bir LLM yargıç verir; insan değerlendirmesi değildir. Benzerlik ölçütüyle çapraz kontrol edilir.
- Wikipedia sayfaları TruthfulQA'nın hazırlandığı tarihten bu yana değişmiş olabilir.
- Ücretsiz API kotası nedeniyle tek bir model ailesi denenebildi.

## Kaynakça

- Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2024). RAGAS: Automated Evaluation of Retrieval Augmented Generation. *EACL 2024 System Demonstrations*.
- He, P., Gao, J., & Chen, W. (2023). DeBERTaV3: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing. *ICLR 2023*.
- Johnson, J., Douze, M., & Jégou, H. (2019). Billion-scale similarity search with GPUs. *IEEE Transactions on Big Data*.
- Lewis, P., vd. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 2020*.
- Lin, S., Hilton, J., & Evans, O. (2022). TruthfulQA: Measuring How Models Mimic Human Falsehoods. *ACL 2022*.
- Manakul, P., Liusie, A., & Gales, M. (2023). SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models. *EMNLP 2023*.
- Niu, C., vd. (2024). RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models. *ACL 2024*.
- Xiao, S., Liu, Z., Zhang, P., & Muennighoff, N. (2023). C-Pack: Packaged Resources To Advance General Chinese Embedding. *arXiv:2309.07597*.
- Zheng, L., vd. (2023). Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets and Benchmarks*.
- LangGraph belgeleri: https://langchain-ai.github.io/langgraph/
