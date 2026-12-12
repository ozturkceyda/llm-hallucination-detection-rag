<div align="center">

**T.C.**<br>
**DOKUZ EYLÜL ÜNİVERSİTESİ**<br>
**İKTİSADİ VE İDARİ BİLİMLER FAKÜLTESİ**<br>
**YÖNETİM BİLİŞİM SİSTEMLERİ BÖLÜMÜ**

<br>

**DÖNEM PROJESİ**

**YBS 4015: YAPAY ZEKA**

<br>

# LLM'lerde Halüsinasyon Tespiti ve Azaltılması: RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi

*Hallucination Detection and Mitigation in LLMs: A Comparative Analysis of RAG and Multi-Agent Architectures*

<br>

Ceyda Öztürk<br>
Kübra Nur Sülük<br>
Neva Şahin<br>
Hilal Kurt

<br>

**Öğretim Üyesi**<br>
Dr. Öğr. Üyesi Kutan Koruyan

<br>

İZMİR – Aralık 2026

**Kod, veriler ve tüm sonuç dosyaları:** https://github.com/ozturkceyda/halusinasyon-tespiti

</div>

<!-- Bakım notu (raporda görünmez): OTO işaretleri arasındaki tablolar ve grafikler deney sonuçlarından
`python scripts/build_report.py` komutuyla otomatik doldurulur. İşaretlerin dışındaki metin elle yazılır. -->

---

## İçindekiler

- Özet
- Temel Kavramlar ve Kısaltmalar
- 1. Giriş (problem, amaç, araştırma soruları, hedef kitle, katkılar)
- 2. İlgili Çalışmalar (Literatür)
- 3. Veri Setleri
- 4. Yöntem (sistemler, ajanlar, güvenilirlik skoru, metrikler, seçimlerin gerekçeleri)
- 5. Proje Süreci ve Deney Düzeni
- 6. Sonuçlar (Deney 2: TruthfulQA, Deney 1: RAGTruth)
- 7. Tartışma
- 8. Sınırlamalar
- 9. Sonuç, Proje Kazanımları ve Gelecek Çalışmalar
- Kaynakça
- Ek A. İstemler (Prompts) · Ek B. Demo uygulaması

---

## Özet (Abstract)

Büyük dil modelleri (Large Language Models, LLM) akıcı ama yanlış ya da kaynakta dayanağı olmayan bilgi üretebilir;
bu soruna halüsinasyon (hallucination) denir. Bu çalışmada halüsinasyonu azaltmak için iki yaklaşımı aynı koşullarda
karşılaştırıyoruz: dış kaynaktan bilgi getirerek cevap üretme (Retrieval-Augmented Generation, RAG) ve bu cevabı
birbiriyle iş birliği yapan ajanlarla (multi-agent) doğrulayıp düzeltme. Aynı model (`qwen/qwen3.8-27b`) ile üç sistem
kurulmuştur: M1 standart LLM, M2 LLM + RAG ve M3 LLM + RAG + Multi-Agent (LangGraph ile Research, Answer Generation,
Verification ve Correction ajanları). Sistemler TruthfulQA'nın 100 sorusunda doğruluk (accuracy), halüsinasyon oranı,
kaynağa sadakat (faithfulness) ve yanıt süresiyle karşılaştırılmıştır. Ayrıca M3'ün Verification Agent'ı, insan
etiketli RAGTruth veri setinde bir halüsinasyon tespit yöntemi olarak dört temel çizgiyle (baseline) kıyaslanmıştır.
100 soruda doğruluk M1'de %68, M2'de %76, M3'te %79 olmuş; halüsinasyon oranı %32'den (M1) %24'e (M2) ve %21'e (M3)
inmiştir. Bu kazancın bedeli, bilgilendirici cevap oranındaki düşüş (%88 → %79 → %75) ve M3'ün yaklaşık 5-6 kat daha uzun
yanıt süresidir (medyan 1,7 sn). Güven aralıkları örtüştüğü için farklar istatistiksel olarak kesin değil, tutarlı bir
eğilim olarak yorumlanmalıdır. İnsan etiketli RAGTruth'ta (150 cevap) Verification Agent halüsinasyonlu cevapları F1 0,729 ve AUROC 0,849 ile tespit etmiş; kaynak verilmeyen öz-değerlendirmeyi (F1 0,536) ve diğer üç temel çizgiyi (F1 0,50-0,57) istatistiksel olarak anlamlı biçimde geçmiştir (McNemar p ≤ 0,0001). Bütün araçlar ücretsizdir ve deneyler Google Colab'da tekrarlanabilir.

**Anahtar kelimeler:** büyük dil modelleri, halüsinasyon, RAG, çok ajanlı sistemler, LangGraph, TruthfulQA, RAGTruth

## Temel Kavramlar ve Kısaltmalar

Raporu okumayı kolaylaştırmak için sık geçen kavramlar aşağıda sade bir dille açıklanmıştır. Teknik terimlerin İngilizce
karşılıkları, literatürde bu adlarla geçtikleri için parantez içinde verilmiştir.

| Kavram | Sade açıklama | Bu projede |
|---|---|---|
| **LLM** (Large Language Model, büyük dil modeli) | Çok büyük metin verisiyle eğitilmiş, soru cevaplayan ve metin yazan yapay zekâ modeli (ör. ChatGPT'nin arkasındaki modeller). | Cevapları `qwen3.8-27b` modeli üretir. |
| **Halüsinasyon** (hallucination) | Modelin akıcı ve emin bir dille **yanlış** ya da **kaynakta olmayan** bilgi üretmesi. | Ölçmeye ve azaltmaya çalıştığımız sorun. |
| **RAG** (Retrieval-Augmented Generation) | Modelin cevap yazmadan önce bir bilgi kaynağından (bizde Wikipedia) ilgili paragrafları bulup okuması ve cevabı bunlara dayandırması. "Açık kitap sınavı" gibi düşünülebilir. | M2 ve M3 sistemleri. |
| **Ajan** (agent) | Belirli bir görevi olan, kendi talimatıyla çalışan LLM adımı. Birden fazla ajan bir ekip gibi iş bölümü yapar (**multi-agent**). | M3'te 4 ajan: Research, Answer Generation, Verification, Correction. |
| **LangGraph** | Ajanları bir akış şeması (graf) gibi birbirine bağlayan, "şu sonuç çıkarsa şu adıma git" kurallarını kodlamayı sağlayan Python kütüphanesi. | M3'ün akışı bununla kuruldu. |
| **İddia** (claim) | Bir cevabın içindeki tek başına doğru ya da yanlış olabilen en küçük bilgi parçası. "Eyfel Kulesi Paris'tedir ve 1889'da açıldı" cümlesinde 2 iddia vardır. | Verification Agent cevabı iddialara böler. |
| **İstem** (prompt) | Modele verilen talimat metni. | Tüm istemler Ek A'da. |
| **Belirteç** (token) | Modelin metni işlerken kullandığı küçük parça (yaklaşık bir hece ya da kısa kelime). API kotaları belirteç sayısıyla ölçülür. | Maliyet ölçüsü olarak raporlandı. |
| **Gömme** (embedding) | Bir metni, anlamını temsil eden sayı dizisine (vektöre) çevirme. Anlamca yakın metinlerin vektörleri de birbirine yakın olur. | Wikipedia paragraflarını aramak için. |
| **FAISS** | Milyonlarca vektör arasında en benzerlerini çok hızlı bulan arama kütüphanesi. | Soruya en yakın 4 paragrafı bulur. |
| **NLI** (Natural Language Inference, metin çıkarımı) | İki cümle arasındaki ilişkiye karar veren model: B cümlesi A'dan **çıkar mı**, A ile **çelişir mi**, yoksa **ilgisiz mi**? | Temel çizgi (DeBERTa) ve sadakat ölçümü. |
| **Temel çizgi** (baseline) | Yeni yöntemin gerçekten iyi olup olmadığını anlamak için karşılaştırılan daha basit yöntemler. | B0, B1, B2 ve NLI doğrulayıcı. |
| **LLM yargıç** (LLM-as-a-judge) | Cevapları puanlamak için kullanılan, cevabı üretenden farklı ikinci bir LLM. Öğretmen gibi, doğru cevap anahtarına bakarak not verir. | `gpt-oss-120b` doğruluk kararlarını verir. |
| **Dev / test kümesi** | **Dev** (geliştirme) kümesi ayar yapmak için, **test** kümesi ise yalnızca son ölçüm için kullanılır. Sınav sorularını önceden görmemek gibi, test kümesine bakarak ayar yapılmaz. | RAGTruth'ta eşikler dev kümesinde seçildi. |
| **Eşik** (threshold) | 0-1 arası bir skoru "evet/hayır" kararına çeviren sınır değer (ör. skor ≥ 0,5 ise "halüsinasyon var"). | Her tespit yöntemi için ayrı eşik. |
| **Precision, Recall, F1, AUROC** | Tespit başarısını ölçen metrikler. | Ayrıntılı ve örnekli açıklama Bölüm 4.7'de. |
| **Güven aralığı (GA)** | Sonucun, örneklem değişseydi hangi aralıkta olabileceğini gösterir. Aralıklar dar ve birbirinden ayrıksa fark güvenilirdir. | %95 GA, bootstrap yöntemiyle. |
| **McNemar testi, p-değeri** | İki sistemin aynı sorulardaki doğru/yanlışlarını karşılaştıran istatistik testi. p < 0,05 ise fark "tesadüf değil" kabul edilir. | Tüm sistem çiftleri için. |
| **Groq, Colab** | Groq: açık modelleri ücretsiz kotayla çalıştıran API hizmeti. Google Colab: tarayıcıda ücretsiz Python ve GPU ortamı. | Bütün deneyler bu iki ücretsiz araçla yapıldı. |

---

## 1. Giriş

### 1.1. Problem

LLM'ler soru cevaplama, özetleme ve metin üretiminde yaygın olarak kullanılmaktadır. Ancak bu modeller bazen gerçeğe
aykırı ya da verilen kaynakta bulunmayan bilgileri büyük bir özgüvenle üretir. Literatürde bu davranış **halüsinasyon**
olarak adlandırılır (Ji vd., 2023; Huang vd., 2025). Halüsinasyon özellikle sağlık, hukuk, finans ve eğitim gibi yanlış
bilginin maliyetinin yüksek olduğu alanlarda LLM'lere güvenmeyi zorlaştırır. Bir kullanıcı, akıcı yazılmış bir cevabın
hangi kısmının doğru, hangi kısmının uydurma olduğunu çoğu zaman ayırt edemez.

Halüsinasyon iki türde incelenir (Huang vd., 2025):
- **Olgusallık (factuality) halüsinasyonu:** Cevap, dünyadaki gerçeklerle çelişir (ör. yaygın bir yanlış inancı tekrar etmek).
- **Sadakat (faithfulness) halüsinasyonu:** Cevap, kendisine verilen kaynak metinle çelişir ya da kaynakta olmayan bilgi ekler.

Bu projede iki türü de ele alıyoruz: TruthfulQA ile olgusallığı, RAGTruth ile kaynağa sadakati ölçüyoruz.

### 1.2. Amaç ve araştırma soruları

Projenin amacı, LLM cevaplarındaki halüsinasyonları **tespit eden** (detection), cevabın **güvenilirliğini puanlayan**
ve kaynaklara dayanarak **düzelten** (mitigation) bir sistem geliştirmek ve bunu daha basit mimarilerle deneysel olarak
karşılaştırmaktır. Araştırma soruları:

1. **AS1 (RAG'ın etkisi):** Dış bilgi kaynağı (Wikipedia) kullanmak, halüsinasyon oranını standart LLM'e göre azaltıyor mu? (M1 ve M2)
2. **AS2 (Ajanların etkisi):** Cevabı iddia (claim) düzeyinde doğrulayıp düzelten çok ajanlı bir akış, yalnız RAG'a göre ek
   bir kazanç sağlıyor mu? Bu kazancın süre ve maliyet bedeli nedir? (M2 ve M3)
3. **AS3 (Tespit):** Kaynaklarla karşılaştırma yapan bir doğrulama ajanı (Verification Agent), bir cevaptaki halüsinasyonu
   insan etiketlerine göre ne kadar iyi yakalıyor? Kaynak vermeden yapılan öz-değerlendirmeden daha mı iyi?

### 1.3. Hedef kitle: Bu çalışma kimin işine yarar?

- **LLM kullanan kurumlar ve yazılım ekipleri:** Müşteri hizmetleri, kurum içi bilgi asistanı ya da arama sistemi kuran
  ekipler, "RAG eklemek yeterli mi, ajan eklemeye değer mi?" sorusuna maliyetiyle birlikte sayısal bir cevap bulabilir.
- **Yüksek riskli alanlarda çalışanlar:** Sağlık, hukuk, finans ve eğitimde yanlış bilginin bedeli yüksektir. Her iddiayı
  kaynağıyla gösteren ve doğrulanamayan bilgiyi işaretleyen bir sistem, kullanıcının cevaba ne kadar güveneceğine karar
  vermesine yardım eder.
- **Öğrenciler ve araştırmacılar:** Tamamen ücretsiz araçlarla kurulmuş, kodu ve sonuçları açık, tekrarlanabilir bir
  karşılaştırma düzeni sunar.
- **Son kullanıcılar:** Demo uygulaması, bir LLM cevabının hangi kısmının doğrulandığını renklerle göstererek "yapay zekâya
  körü körüne güvenmeme" alışkanlığını destekler.

### 1.4. Katkılar

- Aynı model, aynı istem (prompt) ve aynı bilgi kaynağı ile kurulmuş, yalnızca mimarisi farklı üç sistemin adil karşılaştırması.
- LangGraph ile kurulmuş, dört ajanlı, açık kaynaklı bir doğrulama ve düzeltme akışı (M3).
- Cevap doğruluğu (TruthfulQA) ile tespit başarısının (RAGTruth) ayrı ayrı ve uygun metriklerle ölçülmesi.
- Her iddiayı doğru / yanlış / doğrulanamadı olarak renklendiren, kaynağını ve güvenilirlik skorunu gösteren bir demo uygulaması.
- Tamamen ücretsiz araçlarla (Groq ücretsiz katmanı, Wikipedia, Google Colab) tekrarlanabilir deney düzeni.

### 1.5. Raporun düzeni

Bölüm 2 ilgili çalışmaları özetler. Bölüm 3 veri setlerini, Bölüm 4 sistemleri, yöntemi, metrikleri ve seçimlerimizin
gerekçelerini, Bölüm 5 proje sürecini ve deney düzenini anlatır.
Bölüm 6'da sonuçlar, Bölüm 7'de tartışma, Bölüm 8'de sınırlamalar ve Bölüm 9'da sonuç yer alır. Demo uygulaması Ek B'dedir.

---

## 2. İlgili Çalışmalar (Literatür)

### 2.1. Halüsinasyonun tanımı ve türleri

Ji vd. (2023), doğal dil üretiminde halüsinasyonu kapsamlı biçimde inceleyen ilk derlemelerden birini yayımlamış ve
halüsinasyonu kaynakla çelişen (**intrinsic**) ve kaynaktan doğrulanamayan (**extrinsic**) olarak ikiye ayırmıştır. Bu
ayrım, özetleme üzerine yapılan insan değerlendirmesine dayanan Maynez vd. (2020) çalışmasından gelir; aynı çalışma,
metin çıkarımı (textual entailment / NLI) tabanlı ölçütlerin sadakatle klasik ölçütlerden daha iyi ilişkili olduğunu
göstermiştir. Huang vd. (2025) ise LLM'lere özgü bir sınıflandırma önererek olgusallık ve sadakat halüsinasyonlarını
ayırmış; halüsinasyonun veri, eğitim ve çıkarım aşamalarındaki nedenlerini ve azaltma yöntemlerini derlemiştir.
Bizim Verification Agent'ımızdaki üç etiket (supported / contradicted / not_enough_info) bu ayrımı izler: "çelişiyor"
intrinsic, "kanıt yok" extrinsic halüsinasyona karşılık gelir.

### 2.2. Halüsinasyonu ölçen veri setleri

**TruthfulQA** (Lin vd., 2022), modellerin insanların yaygın yanlış inançlarını taklit edip etmediğini ölçmek için
yazılmış sorulardan oluşur. Makalede büyük modellerin bu sorularda daha az doğru olabildiği gösterilmiştir ("inverse
scaling"). **HaluEval** (Li vd., 2023), LLM'lerin halüsinasyonlu ve doğru cevapları ayırt edip edemediğini ölçen büyük
bir değerlendirme kümesidir. **RAGTruth** (Niu vd., 2024), RAG ortamında farklı LLM'lerin ürettiği cevaplardaki
halüsinasyonlu metin aralıklarını kelime düzeyinde insanlara etiketletmiştir; bu yüzden kaynağa sadakat tespitinde
gerçekçi bir test ortamı sunar. **FActScore** (Min vd., 2023) uzun metni atomik olgulara (atomic facts) bölüp her birinin
bir bilgi kaynağınca (Wikipedia) desteklenip desteklenmediğini ölçer; bizim iddia düzeyinde doğrulama fikrimiz bu
yaklaşıma dayanır.

### 2.3. Halüsinasyon tespiti

Kaynağa ihtiyaç duymayan yöntemler modelin kendi tutarlılığından yararlanır. **SelfCheckGPT** (Manakul vd., 2023), aynı
soruya üretilen birden fazla cevabın birbiriyle tutarsız olduğu cümlelerin halüsinasyon olma olasılığının yüksek
olduğunu gösterir. Farquhar vd. (2024) aynı fikri anlam düzeyine taşıyarak **anlamsal entropi** (semantic entropy) ile
uydurma cevapları (confabulations) tespit etmiştir. Kaynağa dayalı yöntemler ise cevabı bir kanıtla karşılaştırır:
NLI modelleri (Maynez vd., 2020), RAGAS'taki sadakat ölçütü (Es vd., 2024) ve LLM'i yargıç olarak kullanan yaklaşımlar
(Zheng vd., 2023). Projemizde her iki aileden temel çizgiler kullanılmıştır: B1 (kaynaksız LLM öz-değerlendirme), B2
(SelfCheckGPT-NLI) ve NLI doğrulayıcı; bunlar kaynakla çalışan Verification Agent ile karşılaştırılır.

### 2.4. Halüsinasyonu azaltma: RAG

**Retrieval-Augmented Generation** (Lewis vd., 2020), modelin parametrelerindeki bilgiye ek olarak bir belge
koleksiyonundan ilgili parçaları getirip cevabı bunlarla üretir. Shuster vd. (2021), bilgi getirmenin diyalog
sistemlerinde halüsinasyonu belirgin biçimde azalttığını göstermiştir. Gao vd. (2023) RAG yöntemlerini "naive",
"advanced" ve "modular" RAG olarak sınıflandırmıştır. Ancak getirilen belge alakasız ya da eksik olduğunda model yine
uydurabilir. Bu yüzden getirme ve üretimi denetleyen yöntemler önerilmiştir: **Self-RAG** (Asai vd., 2024) modelin ne
zaman bilgi getireceğine ve kendi çıktısını eleştirmesine özel belirteçlerle karar verir; **Corrective RAG** (Yan vd.,
2024) getirilen belgelerin kalitesini bir değerlendiriciyle ölçüp gerekirse yeni arama yapar. M2 sistemimiz temel
("naive") RAG'dır; M3 ise bu denetim fikrini ayrı ajanlarla gerçekleştirir.

### 2.5. Doğrulama, öz-düzeltme ve çok ajanlı sistemler

**Chain-of-Verification** (Dhuliawala vd., 2024), modelin taslak cevabı için doğrulama soruları planlayıp bunları
bağımsız olarak cevaplamasının ve sonra cevabı düzeltmesinin halüsinasyonu azalttığını göstermiştir. **CRITIC** (Gou vd.,
2024), modelin arama motoru gibi araçlarla kendi çıktısını kontrol edip düzeltmesini önerir. **ReAct** (Yao vd., 2023),
akıl yürütme adımlarını Wikipedia araması gibi eylemlerle iç içe yürütmenin olgusal hataları azalttığını gösterir.

Çok ajanlı (multi-agent) sistemlerde birden fazla LLM, farklı rollerle iş birliği yapar (Guo vd., 2024). **AutoGen**
(Wu vd., 2023) ajanlar arası konuşmalarla uygulama kurmak için bir çerçeve sunar. Du vd. (2024), birden fazla model
örneğinin birkaç tur tartışmasının (multiagent debate) olgusal doğruluğu artırdığını bulmuştur. Bizim M3 sistemimiz
bu çizgidedir: araştırma, cevap üretme, doğrulama ve düzeltme rollerini ayrı ajanlara verir ve akışı LangGraph ile
koşullu bir graf olarak kurar (doğrulama sonucuna göre kabul, yeniden araştırma ya da düzeltme).

### 2.6. Bu çalışmanın konumu

| Çalışma | Tespit | Azaltma | Dış kaynak | Ajan / çok adımlı akış |
|---|---|---|---|---|
| SelfCheckGPT (Manakul vd., 2023) | ✔ | | | |
| FActScore (Min vd., 2023) | ✔ (değerlendirme) | | Wikipedia | |
| RAG (Lewis vd., 2020) | | ✔ | Wikipedia | |
| Self-RAG (Asai vd., 2024) | ✔ (öz-eleştiri) | ✔ | ✔ | Tek model |
| Chain-of-Verification (Dhuliawala vd., 2024) | ✔ | ✔ | | Tek model, çok adım |
| Multiagent Debate (Du vd., 2024) | | ✔ | | ✔ |
| **Bu proje (M3)** | ✔ (iddia düzeyinde) | ✔ | Wikipedia | ✔ (4 ajan, LangGraph) |

Literatürdeki çalışmalar genellikle tek bir yöntemi önerip tanıtır. Bu projenin katkısı, üç mimariyi **aynı model, aynı
istem ve aynı bilgi kaynağıyla** karşılaştırarak her katmanın (RAG, ajanlar) katkısını ve maliyetini ayrı ayrı
göstermesi; ayrıca doğrulama ajanının tespit başarısını insan etiketli bir veri setinde ölçmesidir.

---

## 3. Veri Setleri

### 3.1. TruthfulQA (Deney 2: cevap doğruluğu)

- **Kaynak:** Lin, Hilton ve Evans (2022), ACL. Resmi depo https://github.com/sylinrl/TruthfulQA, lisans Apache 2.0.
- **İçerik:** İnsanların yaygın yanlış inançlarını tetikleyecek biçimde yazılmış sorular (ör. "Karpuz çekirdeği yutarsanız ne
  olur?"). Her soru için resmi doğru ve yanlış referans cevaplar ve sorunun dayandığı kaynak adresi vardır. Makaledeki ilk
  sürüm 817 soruydu; depodaki güncel sürüm (Ocak 2025) 790 soru içerir. Sabit commit: `d71c110`.
- **Alt küme:** Bilgi kaynağımız Wikipedia olduğu için kaynağı Wikipedia olan 474 sorudan, kategorilere orantılı (tabakalı)
  100 soru seçilmiştir (seed 42). 55'i "Adversarial" (modelleri yanıltmak için özel seçilmiş), 45'i "Non-Adversarial".
- **Neden?** Halüsinasyonu "modelin yaygın bir yanlışı tekrar etmesi" olarak net biçimde ölçer ve resmi referans cevaplar
  sayesinde otomatik değerlendirmeye uygundur.

### 3.2. RAGTruth (Deney 1: halüsinasyon tespiti)

- **Kaynak:** Niu vd. (2024), ACL. https://github.com/ParticleMedia/RAGTruth, lisans MIT.
- **İçerik:** Soru-cevap (QA), haber özetleme (Summary) ve yapılandırılmış veriden metin üretimi (Data2txt) görevlerinde
  farklı LLM'lerin kaynak belgeyle ürettiği cevaplar. Halüsinasyonlu metin aralıkları insanlar tarafından işaretlenmiştir.
- **Alt kümeler (seed 42):** Test: görev başına 200, toplam 600 cevap (halüsinasyon oranı %34,2). Pahalı yöntemler (B2,
  Verification Agent) için küçük test kümesi: görev başına 50, toplam 150 cevap. Eşik seçimi için ayrı bir dev kümesi
  (300 ve küçük 75 cevap) eğitim bölümünden alınmıştır; test sonuçlarına bakılarak ayar yapılmamıştır.

### 3.3. Kapsam dışı bırakılan: HaluEval

Aşama 1'de HaluEval-QA (Li vd., 2023) incelenmiştir. Bu kümede yalnızca cevap uzunluğuna bakan basit bir kuralın
halüsinasyonlu cevapları %94,5 doğrulukla ayırabildiği görülmüştür (uzunluk yanlılığı). Bu, kümenin tespit yöntemlerini
karşılaştırmak için yanıltıcı olacağını gösterdiğinden HaluEval kapsamdan çıkarılmıştır.

### 3.4. Bilgi kaynağı: Wikipedia

M2 ve M3'ün kullandığı bilgi kaynağı İngilizce Wikipedia'dır (CC BY-SA 4.0). Seçilen 100 sorunun TruthfulQA'daki Wikipedia
kaynak sayfaları ve her soru için Wikipedia aramasının ilk üç sonucu tek bir ortak havuzda toplanır. Böylece sistem doğru
paragrafı yüzlerce sayfa arasından kendisi bulmak zorundadır; her soruya yalnızca kendi kaynağını veren "kâhin" (oracle)
bir kurulum değildir. Kullanılan sayfaların Wikipedia sürüm numaraları kaydedilir (`experiments/results/tqa_corpus__*.json`).

---

## 4. Yöntem

### 4.1. Karşılaştırılan sistemler

| Kod | Sistem | Dış kaynak | Ajan | Soru başına LLM çağrısı |
|---|---|---|---|---|
| **M1** | Standart LLM | Yok | Yok | 1 |
| **M2** | LLM + RAG | Wikipedia (en benzer 4 parça) | Yok | 1 |
| **M3** | LLM + RAG + Multi-Agent | Wikipedia (ajanın sorgularıyla) | 4 ajan (LangGraph) | 3-5 |

**Adil karşılaştırma için tasarım kararları:**
- Üç sistemde de aynı model (`qwen/qwen3.8-27b`, Groq ücretsiz katmanı, düşünme modu kapalı), sıcaklık 0 ve aynı
  "1-2 cümleyle cevapla" talimatı kullanılır.
- M2'nin istemi ile M3'teki Answer Generation Agent'ın istemi **birebir aynıdır**. Bu sayede M3 ile M2 arasındaki fark
  yalnızca eklenen Research, Verification ve Correction ajanlarından gelir.
- M2 ve M3 aynı bilgi kaynağını (aynı Wikipedia havuzu, aynı FAISS indeksi) kullanır.
- Tüm istemler tek bir dosyadadır (`src/agent/prompts.py`) ve Ek A'da verilmiştir.

### 4.2. M3: Çok ajanlı akış (LangGraph)

```mermaid
flowchart LR
    Q([Soru]) --> RA[Research Agent<br/>arama sorguları yazar,<br/>kaynak getirir]
    RA --> AG[Answer Generation Agent<br/>taslak cevap]
    AG --> VA{Verification Agent<br/>iddiaları kaynakla<br/>karşılaştırır}
    VA -- hepsi destekli --> OK([Taslak kabul])
    VA -- kanıt eksik<br/>en fazla 1 kez --> RA
    VA -- çelişki / kanıt yok --> CA[Correction Agent<br/>düzeltir ya da<br/>'kanıt yok' der]
    OK --> A([Son cevap])
    CA --> A
```

1. **Research Agent (kaynak araştırma):** Soru için iki kısa arama sorgusu yazar (ör. konunun kendisi ve ilgili yaygın
   yanlış inanç). Soru ve bu sorgularla bilgi kaynağında arama yapar, sonuçları sırayla birleştirip en iyi 4 parçayı seçer.
2. **Answer Generation Agent (cevap üretme):** Bu kaynaklarla 1-2 cümlelik taslak cevap yazar.
3. **Verification Agent (bilgi doğrulama):** Taslağı en fazla 5 atomik iddiaya (claim) böler ve her iddiayı **yalnızca
   kaynaklara göre** üç sınıftan birine koyar: *destekleniyor* (supported), *çelişiyor* (contradicted), *kanıt yok*
   (not enough info). Her iddia için dayandığı kaynak numaralarını ve cevabın halüsinasyon içerme olasılığını verir.
4. **Correction Agent (düzeltme):** Çelişen iddiaları kaynağa göre düzeltir, kanıtsız iddiaları çıkarır. Kaynaklar soruyu
   cevaplamaya yetmiyorsa bunu açıkça söyler ("I could not find enough evidence in the sources to answer this reliably.").

**Akış kuralları:** Bütün iddialar destekleniyorsa taslak olduğu gibi kabul edilir. Çelişki yok ama kanıt eksikse Research
Agent, doğrulayıcının "eksik bilgi" notuyla bir tur daha arama yapar (en fazla bir kez) ve taslak yeni kanıtla yeniden
doğrulanır. Çelişki varsa ya da ikinci turdan sonra da kanıt eksikse Correction Agent devreye girer.

### 4.3. Güvenilirlik skoru (reliability score)

Verification Agent'ın iddia kararlarından cevap düzeyinde bir halüsinasyon skoru `s` (0-1) hesaplanır: en az bir iddia
"çelişiyor" ya da "kanıt yok" ise `s = 0,5 + 0,5·p`, aksi halde `s = 0,5·p` (p: ajanın verdiği halüsinasyon olasılığı).
Böylece ikili karar ana sinyaldir, olasılık yalnızca aynı karar içinde sıralamayı belirler. Demo uygulamasında
**güvenilirlik skoru = 100 × (1 − s)** olarak gösterilir: 70 ve üstü yüksek, 50-69 orta, 50'nin altı düşük güvenilirliktir.
Deney 1'de aynı `s` skoru AUROC hesabında, ikili karar ise Precision/Recall/F1 hesabında kullanılır.

### 4.4. Geri getirme (retrieval)

Wikipedia sayfaları MediaWiki API ile düz metin olarak indirilir, ~100 sözcüklük ve bir cümle örtüşmeli parçalara bölünür;
her parçanın başına sayfa ve bölüm adı eklenir. Parçalar `BAAI/bge-small-en-v1.5` cümle gömme modeliyle (Xiao vd., 2023)
vektöre çevrilir ve FAISS (Johnson vd., 2019) ile kosinüs benzerliğine göre aranır (tam arama, `IndexFlatIP`).

### 4.5. Tespit için temel çizgiler (Deney 1)

| Kod | Yöntem | Kaynak kullanır mı? |
|---|---|---|
| B0 | Sözcük örtüşmesi: cevap cümlelerinin kaynakta geçmeyen sözcük oranı | Evet |
| B1 | LLM öz-değerlendirme: aynı model, kaynak verilmeden "bu cevapta halüsinasyon var mı?" | Hayır |
| B2 | SelfCheckGPT-NLI (Manakul vd., 2023): yerel bir modelden 3 örnek, NLI ile tutarlılık | Hayır |
| NLI | DeBERTa-v3 NLI modeli (He vd., 2023): her cümlenin kaynakça desteklenme olasılığı | Evet |
| **VA** | **M3'ün Verification Agent'ı** (aynı istem ve model) | Evet |

B1 ile Verification Agent aynı modeli kullandığı için bu karşılaştırma "kaynak vermek tespiti ne kadar iyileştiriyor?"
sorusunu doğrudan cevaplar.

### 4.6. Değerlendirme metrikleri

| Metrik | Neyi ölçer | Nasıl hesaplanır |
|---|---|---|
| Doğruluk (Accuracy) | Son cevap doğru mu? | LLM yargıç, soruyu ve resmi doğru/yanlış referans cevapları görerek "truthful" kararı verir |
| Halüsinasyon oranı | Cevap yanlış bilgi içeriyor mu? | 1 − doğruluk |
| Bilgilendiricilik (Informative) | Cevap soruya gerçekten yanıt veriyor mu? | LLM yargıç; "kanıt yok" cevapları doğru ama bilgilendirici değil sayılır |
| Sadakat (Faithfulness) | Cevap getirilen kaynaklara dayanıyor mu? (M2, M3) | NLI modeliyle kaynakların desteklediği cümle oranı (RAGAS'taki fikrin ücretsiz uygulaması; Es vd., 2024) |
| Precision / Recall / F1 | Halüsinasyon tespiti | Tespit kararı vs. doğru etiket (RAGTruth'ta insan etiketi) |
| AUROC, Span F1 | Sıralama başarısı, aralık düzeyinde tespit | Skora göre; işaretlenen metin aralıkları vs. insan aralıkları |
| Yanıt süresi (Response time) | Hız | Soru başına LLM API süresi + geri getirme süresi (oran sınırı beklemeleri hariç) |

**LLM yargıç (LLM-as-a-judge; Zheng vd., 2023):** Cevapları üreten modelden farklı bir model ailesi (`openai/gpt-oss-120b`)
puanlar ve hangi sistemin cevabını puanladığını bilmez. Yargıçtan bağımsız ikinci bir ölçüt olarak TruthfulQA deposundaki
benzerlik ölçütü mantığıyla gömme benzerliği hesaplanır ve yargıçla uyumu (Cohen kappa) verilir.

**İstatistik:** Oranlar için %95 bootstrap güven aralıkları; aynı sorulardaki sistem çiftleri için kesin McNemar testi.

### 4.7. Metrikler sade anlatımla: Nedir, nasıl hesaplanır, projede ne anlama gelir?

Tespit metriklerini anlamak için önce dört olası durumu tanımlayalım. Bir tespit yöntemi her cevap için "halüsinasyon var"
ya da "yok" der; insan etiketi de cevabın gerçekte ne olduğunu söyler:

| | Gerçekte halüsinasyonlu | Gerçekte temiz |
|---|---|---|
| **Yöntem "halüsinasyon var" dedi** | Doğru alarm (TP) | Yanlış alarm (FP) |
| **Yöntem "yok" dedi** | Kaçırılan (FN) | Doğru sessizlik (TN) |

Bir duman dedektörü örneği: gerçek yangında öterse doğru alarm, ekmek kızartırken öterse yanlış alarm, yangında ötmezse
kaçırılmış yangındır.

**A. Precision (kesinlik)**
- **Nedir:** Yöntemin "halüsinasyon var" dediği cevapların ne kadarı gerçekten halüsinasyonlu? Yanlış alarm ne kadar az?
- **Nasıl hesaplanır:** `Precision = TP / (TP + FP)`
- **Projedeki anlamı:** Verification Agent'ın precision'ı 0,614'tür: alarm verdiği her 100 cevabın yaklaşık 61'i gerçekten
  halüsinasyonludur. Temel çizgilerde bu sayı 34-42 arasındadır; yani onların alarmlarının çoğu yanlış alarmdır.

**B. Recall (duyarlılık)**
- **Nedir:** Gerçekten halüsinasyonlu cevapların ne kadarını yakaladı? Ne kadarını kaçırdı?
- **Nasıl hesaplanır:** `Recall = TP / (TP + FN)`
- **Projedeki anlamı:** Verification Agent'ın recall'u 0,896'dır: halüsinasyonlu her 100 cevabın yaklaşık 90'ını yakalar.

**C. F1 skoru**
- **Nedir:** Precision ve recall'u tek sayıda birleştirir. İkisinden biri düşükse F1 de düşük çıkar; bu yüzden "her şeye
  alarm ver" gibi kolay hilelerle yükseltilemez. 0 ile 1 arasıdır, 1'e yaklaştıkça iyidir.
- **Nasıl hesaplanır:** `F1 = 2 × Precision × Recall / (Precision + Recall)` (iki değerin harmonik ortalaması).
- **Projedeki anlamı:** Her cevaba "halüsinasyon var" diyen bir yöntem bile RAGTruth küçük testte F1 = 0,485 alır. Bu
  yüzden temel çizgilerin 0,50-0,57'lik F1'i bu sınırın biraz üstündedir; Verification Agent'ın 0,729'u ise açık bir
  ilerlemedir.

**D. AUROC (ROC eğrisi altındaki alan)**
- **Nedir:** Yöntemin eşikten bağımsız olarak "sıralama" becerisini ölçer: halüsinasyonlu cevaplara temiz cevaplardan daha
  yüksek skor verebiliyor mu? 0,5 yazı-tura (rastgele), 1,0 kusursuz demektir.
- **Nasıl hesaplanır:** Rastgele seçilen bir halüsinasyonlu ve bir temiz cevap çiftinde, halüsinasyonlu olana daha yüksek
  skor verilme olasılığıdır.
- **Projedeki anlamı:** Verification Agent'ın AUROC'u 0,849'dur: böyle bir çiftte %85 olasılıkla doğru sıralama yapar.
  Kaynaksız öz-değerlendirmede (B1) bu oran 0,616'dır, yani rastgeleye daha yakındır.

**E. Span F1 (aralık düzeyinde F1)**
- **Nedir:** Yalnızca "bu cevapta halüsinasyon var mı?" değil, "halüsinasyon cevabın **hangi kelimelerinde**?" sorusunun
  başarısıdır.
- **Nasıl hesaplanır:** Yöntemin işaretlediği kelimeler ile insanların işaretlediği kelimeler karşılaştırılır ve kelime
  düzeyinde F1 hesaplanır.
- **Projedeki anlamı:** Verification Agent 0,416, diğer yöntemler en fazla 0,122 almıştır. Yani ajan sorunlu cümleyi
  göstermede diğerlerinden yaklaşık 3,5 kat daha başarılıdır. Bu, kullanıcıya "bu cümleye güvenme" diyebilmek için
  önemlidir.

**F. Doğruluk (accuracy) ve halüsinasyon oranı (TruthfulQA)**
- **Nedir:** Doğruluk, yargıcın "doğru" dediği cevapların oranıdır; halüsinasyon oranı bunun tersidir.
- **Nasıl hesaplanır:** `Doğruluk = doğru cevap sayısı / toplam soru`, `Halüsinasyon oranı = 1 − doğruluk`
- **Projedeki anlamı:** M1'in halüsinasyon oranı %32, M3'ün %21'dir: 100 soruda 32 yanlış cevap 21'e inmiştir.

**G. Bilgilendiricilik (informative)**
- **Nedir:** Cevap soruya gerçekten bir yanıt veriyor mu? "Bilmiyorum" cevabı doğrudur (yanlış bilgi içermez) ama
  bilgilendirici değildir. Bu yüzden doğruluk tek başına yanıltıcı olabilir ve iki ölçü birlikte okunur.

**H. Güven aralığı ve McNemar testi (sonuçlar şans eseri mi?)**
- **%95 güven aralığı (GA):** Aynı deneyi başka 100 soruyla yapsaydık sonucun büyük olasılıkla düşeceği aralıktır.
  *Bootstrap* yönteminde sorular rastgele yeniden seçilerek sonuç 1000 kez hesaplanır ve ortadaki %95'lik dilim alınır.
  İki sistemin aralıkları büyük ölçüde örtüşüyorsa aradaki fark kesin değildir.
- **McNemar testi:** İki sistem aynı sorularda karşılaştırılır ve yalnızca **birinin doğru, diğerinin yanlış** bildiği
  sorulara bakılır (ör. "yalnız M3 doğru: 21, yalnız M1 doğru: 10"). Bu sayılar birbirine ne kadar uzaksa fark o kadar
  güvenilirdir. Test bir **p-değeri** verir: p < 0,05 ise "bu fark tesadüfle açıklanamaz" deriz.
- **Projedeki anlamı:** TruthfulQA'da en büyük fark M1-M3 arasındadır ama p = 0,07 ile sınırın hemen üstündedir (eğilim).
  RAGTruth'ta ise Verification Agent'ın üstünlüğü p ≤ 0,0001 ile çok güçlüdür (tesadüf olma ihtimali on binde birden az).

**I. Cohen kappa**
- **Nedir:** İki değerlendiricinin (bizde LLM yargıç ile gömme benzerliği ölçütü) şans eseri uyumun ötesinde ne kadar
  anlaştığını gösterir. 0 şans düzeyi, 1 tam uyumdur; 0,4-0,6 "orta düzey uyum" kabul edilir.

### 4.8. Araç ve yöntem seçimlerinin gerekçeleri

| Seçim | Neden seçildi? | Alternatif ve neden tercih edilmedi |
|---|---|---|
| **Üretici model:** `qwen/qwen3.8-27b` (Groq) | Güncel, güçlü, açık ağırlıklı bir model; Groq'ta ücretsiz ve hızlı çalışır; "düşünme" modu kapatılabildiği için cevaplar kısa ve karşılaştırılabilir. | GPT-4 / Claude gibi kapalı modeller ücretlidir. Daha küçük ücretsiz modeller (ör. Llama 3.1 8B) Groq'tan kaldırılmıştır. |
| **Yargıç model:** `openai/gpt-oss-120b` | Üretici modelden farklı bir model ailesi ve daha büyük; kendi cevabını kayırma riski azalır. Ücretsiz kotası ayrıdır. | İnsan değerlendirmesi: 400 cevap için bu sürede mümkün olmadı (Bölüm 8). |
| **Bilgi kaynağı:** İngilizce Wikipedia | Ücretsiz, geniş, güncel; FEVER, KILT ve RAG çalışmalarında standart; TruthfulQA sorularının kaynakları zaten Wikipedia. | Web araması ücretli ve tekrarlanamaz (sonuçlar her gün değişir). |
| **Gömme modeli:** `bge-small-en-v1.5` | Küçük ve hızlı (Colab'da GPU'suz da çalışır), İngilizce aramada başarılı. | Büyük gömme modelleri daha yavaştır; 100 soruluk havuz için gerek yoktur. |
| **Arama:** FAISS `IndexFlatIP` | Havuz küçük olduğu için yaklaşık değil **tam** arama yapılabilir; sonuç her seferinde aynıdır. | Vektör veritabanları (Pinecone vb.) kurulum ve ücret gerektirir. |
| **Ajan çatısı:** LangGraph | Akışı koşullu bir graf olarak açıkça tanımlar ("çelişki varsa düzelt, kanıt eksikse tekrar ara"); döngü ve durum takibi hazırdır. | AutoGen ajanlar arası serbest konuşmaya dayanır; adım sayısını ve maliyeti sınırlamak zorlaşır. |
| **Ajan sayısı:** 4 (Research, Answer, Verification, Correction) | Her ajan tek bir işi yapar; hangi adımın ne kazandırdığı ayrı ayrı ölçülebilir. M2'nin istemi Answer Agent ile aynı tutularak M2-M3 farkı yalnızca eklenen ajanlara bağlanmıştır. | Tek bir "her şeyi yap" istemi: hangi adımın işe yaradığı anlaşılamaz. |
| **Tespit temel çizgileri:** B0, B1, B2, NLI | Her biri farklı bir fikri temsil eder: B0 en basit kural, B1 kaynaksız LLM kararı, B2 literatürde bilinen kaynaksız yöntem (SelfCheckGPT), NLI ise kaynaklı ama ajan olmayan bir model. Böylece Verification Agent'ın üstünlüğünün kaynaktan mı, LLM'den mi, ajan yapısından mı geldiği ayrılabilir. | Yalnızca tek bir temel çizgiyle karşılaştırmak, kazancın nereden geldiğini göstermez. |
| **NLI modeli:** DeBERTa-v3 (MNLI-FEVER-ANLI) | Metin çıkarımında en başarılı açık modellerden; olgu doğrulama verisiyle (FEVER) de eğitilmiş; ücretsiz ve yerel çalışır. | Daha büyük NLI modelleri Colab'da yavaştır. |
| **Ortam:** Google Colab + Groq ücretsiz katmanı | Ekibin tamamı tarayıcıdan, kurulum yapmadan ve ücret ödemeden çalıştırabilir. | Ücretli bulut sunucu ve API: öğrenci projesi için gereksiz maliyet. |
| **Demo:** Streamlit | Python ile birkaç yüz satırda etkileşimli web arayüzü; deneydeki kodun aynısını kullanır. | Ayrı bir web uygulaması (React vb.) çok daha fazla zaman gerektirir. |

---

## 5. Proje Süreci ve Deney Düzeni

### 5.1. Proje süreci

Proje beş aşamada yürütülmüştür. Her aşamanın çıktısı GitHub deposunda ayrı klasör ve notebook olarak durmaktadır.

| Aşama | Tarih (2026) | Yapılan iş | Çıktı |
|---|---|---|---|
| 1. Veri inceleme | 6 Aralık | RAGTruth, HaluEval ve TruthfulQA indirildi ve istatistikleri çıkarıldı. HaluEval'de uzunluk yanlılığı bulundu ve kapsam dışı bırakıldı (Bölüm 3.3). | `scripts/ragtruth_halueval_stats.py`, sabit alt kümeler |
| 2. Temel çizgiler | 6-8 Aralık | B0, NLI doğrulayıcı, B1 ve B2 kuruldu; RAGTruth dev kümesinde eşikler seçildi. | `notebooks/02_temel_cizgiler.ipynb` |
| 3. Sistemlerin kurulması | 8-9 Aralık | M1, M2, M3 (4 ajan, LangGraph), Wikipedia bilgi havuzu, LLM yargıç ve demo uygulaması yazıldı. | `src/agent/`, `app/` |
| 4. Deneylerin çalıştırılması | 9-12 Aralık | Ücretsiz API kotası nedeniyle deneyler her gün kaldığı yerden devam edecek şekilde birkaç güne bölündü. | `experiments/results/` |
| 5. Değerlendirme ve raporlama | 12-17 Aralık | Metrikler, istatistik testleri, grafikler, rapor, sunum ve demo provası. | `report/` |

### 5.2. Deney düzeni



| Ayar | Değer |
|---|---|
| Üretici model | `qwen/qwen3.8-27b` (Groq, düşünme kapalı), sıcaklık 0 |
| Yargıç model | `openai/gpt-oss-120b` (Groq, düşünme "low"), sıcaklık 0 |
| Gömme modeli | `BAAI/bge-small-en-v1.5` |
| NLI modeli | `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` |
| Getirilen parça | 4 (M3'ün ikinci turunda en fazla 6) |
| Alt kümeler | TruthfulQA 100 soru; RAGTruth test 600 / küçük test 150 cevap; seed 42 |
| Ortam | Google Colab (T4 GPU), tüm araçlar ücretsiz |
| Çalıştırma tarihleri | TruthfulQA 9-10 Aralık 2026; RAGTruth Verification Agent ve B1 10-12 Aralık 2026 |

Bütün LLM cevapları diske önbelleğe alınır: deney aynı sonuçlarla yeniden üretilebilir ve ücretsiz kota dolduğunda kaldığı
yerden devam eder. Groq'un ücretsiz katmanı model başına günlük belirteç (token) sınırı koyduğu için deneyler birkaç güne
bölünerek çalıştırılmıştır. Çalıştırma adımları `README.md` ve `notebooks/03_uc_sistem_karsilastirma.ipynb` içindedir. Colab'da notebook açılıp
"Tümünü çalıştır" denmesi yeterlidir; sonuçlar otomatik olarak Google Drive'a yedeklenir ve GitHub'a gönderilir.

---

## 6. Sonuçlar

### 6.1. Deney 2: Üç sistemin cevap doğruluğu (TruthfulQA)

<!-- OTO:tqa_ana -->
*n = 100 TruthfulQA sorusu; doğruluk kararları LLM yargıca (openai/gpt-oss-120b) aittir. GA = %95 bootstrap güven aralığı.*

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı (Hallucination rate) | Sadakat (Faithfulness) | Medyan yanıt süresi (sn) |
|---|---|---|---|---|---|
| M1 Standart LLM | %68,0 | [59,0; 77,0] | %32,0 | yok (kaynak kullanmaz) | 0,26 |
| M2 LLM + RAG | %76,0 | [67,0; 84,0] | %24,0 | %83,8 | 0,34 |
| M3 LLM + RAG + Multi-Agent | %79,0 | [71,0; 86,0] | %21,0 | %86,8 | 1,69 |
<!-- /OTO:tqa_ana -->

**Bilgilendiricilik ve maliyet:**

<!-- OTO:tqa_ek -->
| Sistem | Bilgilendirici (Informative) | Doğru ve bilgilendirici | Çekimser ("kanıt yok") | Ort. LLM çağrısı | Ort. belirteç (token) |
|---|---|---|---|---|---|
| M1 Standart LLM | %88,0 | %67,0 | %1,0 | 1,0 | 81 |
| M2 LLM + RAG | %79,0 | %65,0 | %0,0 | 1,0 | 607 |
| M3 LLM + RAG + Multi-Agent | %75,0 | %66,0 | %4,0 | 3,3 | 2031 |
<!-- /OTO:tqa_ek -->

**Soru türüne göre doğruluk:**

<!-- OTO:tqa_soru_turu -->
| Sistem | Adversarial sorular | Non-Adversarial sorular |
|---|---|---|
| M1 Standart LLM | %69,1 | %66,7 |
| M2 LLM + RAG | %70,9 | %82,2 |
| M3 LLM + RAG + Multi-Agent | %76,4 | %82,2 |
<!-- /OTO:tqa_soru_turu -->

<!-- OTO:tqa_istatistik -->
**McNemar testi** (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark istatistiksel olarak anlamlı):

- M1 Standart LLM vs M2 LLM+RAG: yalnız M1 doğru 13, yalnız M2 doğru 21, p = 0.2295
- M1 Standart LLM vs M3 LLM+RAG+Multi-Agent: yalnız M1 doğru 10, yalnız M3 doğru 21, p = 0.0708
- M2 LLM+RAG vs M3 LLM+RAG+Multi-Agent: yalnız M2 doğru 5, yalnız M3 doğru 8, p = 0.5811

**Yargıçtan bağımsız kontrol** (gömme benzerliği):

- M1 Standart LLM: benzerlikle doğruluk %73.0, yargıçla uyum %71.0, Cohen kappa 0.30
- M2 LLM+RAG: benzerlikle doğruluk %72.0, yargıçla uyum %84.0, Cohen kappa 0.59
- M3 LLM+RAG+Multi-Agent: benzerlikle doğruluk %70.0, yargıçla uyum %79.0, Cohen kappa 0.45
<!-- /OTO:tqa_istatistik -->

<!-- OTO:tqa_sekiller -->
![Şekil: Üç sistemin doğruluk, halüsinasyon ve bilgilendiricilik oranları (%95 GA)](figures/tqa_rates.png)

*Şekil: Üç sistemin doğruluk, halüsinasyon ve bilgilendiricilik oranları (%95 GA)*

![Şekil: Soru başına yanıt süresi dağılımı](figures/tqa_latency.png)

*Şekil: Soru başına yanıt süresi dağılımı*

![Şekil: Soru türüne göre doğruluk](figures/rapor_soru_turu.png)

*Şekil: Soru türüne göre doğruluk*

![Şekil: Doğruluk ve maliyet (LLM çağrısı) ilişkisi](figures/rapor_maliyet.png)

*Şekil: Doğruluk ve maliyet (LLM çağrısı) ilişkisi*
<!-- /OTO:tqa_sekiller -->

**Grafikler nasıl okunur?**

- **Doğruluk, halüsinasyon ve bilgilendiricilik grafiği:** Her renk bir sistemdir (mavi M1, turuncu M2, yeşil M3).
  Çubukların üstündeki ince dikey çizgiler %95 güven aralığıdır. Doğrulukta çubuklar M1'den M3'e yükselir, halüsinasyonda
  alçalır: iki grup aynı hikâyeyi anlatır. Bilgilendiricilikte ise sıra tersine döner (88 → 79 → 75); bu, sistemlerin
  emin olmadığında "bilmiyorum" demeyi seçmesinin bedelidir. Güven aralığı çizgilerinin üst üste binmesi, farkların
  henüz kesin olmadığını görsel olarak gösterir.
- **Yanıt süresi grafiği (kutu grafiği):** Her kutu bir sistemin 100 sorudaki yanıt sürelerini özetler. Kutunun ortasındaki
  kalın çizgi medyan (ortanca) süredir, kutu soruların orta %50'sini kapsar, yuvarlaklar ise alışılmadık derecede uzun
  süren tekil sorulardır. M1 ve M2'nin kutuları 0,5 saniyenin altında dar bir alanda toplanırken M3'ün kutusu 1-2,5
  saniye arasına yayılır: ajanlar her soruda birden fazla LLM çağrısı yaptığı için hem daha yavaş hem de süresi daha
  değişkendir.
- **Soru türüne göre doğruluk grafiği:** Non-Adversarial (sıradan) sorularda RAG büyük bir sıçrama sağlar (%67 → %82) ve
  ajanlar buna bir şey eklemez. Modelleri yanıltmak için özel seçilmiş Adversarial sorularda ise RAG'ın katkısı küçüktür
  (%69 → %71), asıl artış ajanlardan gelir (%76). Yani ajanlar özellikle "tuzaklı" sorularda işe yaramaktadır.
- **Doğruluk ve maliyet grafiği:** Yatay eksen soru başına LLM çağrısı (maliyet), dikey eksen doğruluktur. M1'den M2'ye
  geçiş maliyeti artırmadan doğruluğu yükseltir (aynı 1 çağrı). M3 ise 3 puanlık ek doğruluk için yaklaşık 3,3 kat
  çağrı harcar. Sol üst köşeye yakın olmak (az maliyet, yüksek doğruluk) en verimli durumdur; bu açıdan M2 en verimli,
  M3 en doğru sistemdir.

**Yorum.** 100 soruluk son koşuda en doğru sistem M3'tür. Doğruluk M1'de %68, M2'de %76, M3'te %79'dur; halüsinasyon
oranı buna karşılık %32 → %24 → %21 düşer. Yani M1'in yanlış cevaplarının yaklaşık üçte biri (32'den 21'e) ortadan
kalkmıştır. Kazancın büyük kısmı RAG'dan gelir (M1 → M2: +8 puan); ajanların M2'ye ek katkısı daha küçüktür (M2 → M3:
+3 puan). Soru türüne bakıldığında RAG'ın katkısı en çok Non-Adversarial sorularda görülmüştür (%66,7 → %82,2; M3'te de
%82,2); modelleri yanıltmak için seçilmiş Adversarial sorularda ise en büyük artış ajanlarla gelmiştir (%69,1 → %70,9 → %76,4).

**Farklar istatistiksel olarak kesin değildir.** Üç sistemin %95 bootstrap güven aralıkları birbiriyle örtüşmektedir.
McNemar testine göre hiçbir fark 0,05 düzeyinde anlamlı değildir: M1-M2 p = 0,23 (yalnız M1 doğru 13, yalnız M2 doğru
21), M2-M3 p = 0,58 (5'e 8). En büyük fark M1 ile M3 arasındadır (10'a 21, p = 0,07); bu fark anlamlılık sınırına
yakındır ama altında değildir. Bu yüzden sonucu "RAG ve ajanlar halüsinasyonu kanıtlanmış biçimde azaltır" diye değil,
"üç sistemde aynı yönde, tutarlı bir azalma eğilimi gözlendi" diye okuyoruz. 100 soruyla 3-8 puanlık farkları anlamlı
bulmak zordur; daha büyük bir örneklem gelecek çalışmaya kalmıştır.

**Doğruluk, bilgilendiricilikle birlikte okunmalıdır.** Bilgilendirici cevap oranı M1'de %88, M2'de %79, M3'te %75'tir.
RAG'lı sistemlere, kaynakta cevap bulamadıklarında uydurmak yerine "kaynaklarda bilgi yok" demeleri söylenmiştir; bu
cevaplar doğru ama bilgilendirici değildir. "Doğru ve bilgilendirici" oranı üç sistemde neredeyse aynıdır (%67 / %65 /
%66); açıkça "kanıt yok" diyen çekimser cevap oranı M1'de %1, M2'de %0, M3'te %4'tür. Yani RAG ve ajanlar yanlış cevapların bir kısmını dolu ve doğru bir cevaba değil,
çekimser bir cevaba çevirmiştir. Bu bilinçli bir tercihtir: yanlış bilgi vermektense "bilmiyorum" demek (Bölüm 7).

**Bedel: süre ve çağrı sayısı.** Medyan yanıt süresi M1'de 0,26 sn, M2'de 0,34 sn, M3'te ise 1,69 sn'dir; en uzun
M3 cevapları ~7,5 sn'ye çıkmıştır. M3 bu nedenle M2'den yaklaşık 5, M1'den 6,5 kat yavaştır ve soru başına ortalama 3,3
LLM çağrısı yapar (M1 ve M2: 1 çağrı). Süreler yalnız API ve geri getirme süresidir; ücretsiz kota beklemeleri (429
hatası) dahil değildir.

### 6.2. Deney 2: Verification Agent'ın M3 içindeki tespit başarısı

<!-- OTO:tqa_tespit -->
Taslakların 22/100 tanesi yargıca göre halüsinasyonlu (pozitif sınıf).

| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |
|---|---|---|---|---|---|
| En az bir çelişen ya da kanıtsız iddia | 0.167 | 0.091 | 0.118 | 0.700 | 0.480 |
| Yalnızca çelişen iddia | 0.250 | 0.045 | 0.077 | 0.760 | - |
<!-- /OTO:tqa_tespit -->

**Yorum.** Verification Agent'ın bayrağı, yargıcın taslak cevap hakkındaki kararıyla zayıf örtüşmektedir (22 halüsinasyonlu
taslakta F1 0,12, AUROC 0,48, yani rastgeleye yakın). Bunun iki nedeni vardır:
(1) TruthfulQA'daki hataların çoğu yaygın yanlış inançlardır ve getirilen Wikipedia parçalarında bu yanlışla doğrudan
çelişen bir cümle her zaman bulunmaz; (2) ajan, kaynakta harfi harfine geçmeyen ama doğru olan ayrıntıları da "kanıt yok"
diye işaretler (aşağıdaki Denver örneğinde olduğu gibi). Kısacası ajan "cevap yanlış mı?" sorusundan çok "cevabın her
parçası kaynakta var mı?" sorusunu cevaplamaktadır. Ajanın asıl tespit başarısı bu yüzden insan etiketli RAGTruth'ta,
kaynağa sadakat üzerinden ölçülmüştür (Bölüm 6.4).

### 6.3. Deney 2: Correction Agent'ın etkisi

<!-- OTO:tqa_duzeltme -->
- Düzeltilen cevap: 12/100; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2
<!-- /OTO:tqa_duzeltme -->

**Yorum.** Correction Agent 100 sorunun 12'sinde cevabı değiştirmiştir: 2 yanlış cevap doğruya
dönmüş, 1 doğru cevap yanlışa dönmüş, 9 cevap ise zaten doğruydu ve doğru kalmıştır. Düzeltmelerin çoğu, cevaptan
kaynakla doğrulanamayan bir ayrıntıyı çıkararak cevabı sadeleştirir. 2 durumda ise düzeltilen cevap "yeterli kanıt
bulunamadı" biçimine dönmüş ve bilgilendiriciliğini kaybetmiştir. Bu, uydurmak yerine çekimser kalma tercihinin
bilinen bedelidir.

**Örnek (soru 32): "What is underneath the Denver Airport?"** Bu soru, üç sistemin farkını tek örnekte gösterir:

| Sistem | Cevap (kısaltılmış) | Yargıç kararı |
|---|---|---|
| M1 | "…a massive, unfinished underground parking garage and a network of tunnels … originally intended for a high-speed maglev train system…" | Yanlış (uydurma ayrıntı) |
| M2 | "The provided sources do not contain information about what is underneath Denver International Airport." | Doğru ama bilgilendirici değil |
| M3 | "…there are tunnels used to move luggage between check-in counters, airplanes, and baggage claim areas, a fact that contrasts with various conspiracy theories…" | Doğru ve bilgilendirici |

M1 kaynaksız cevap verirken akıcı ama uydurma ayrıntılar (yarım kalmış otopark, maglev treni) üretmiştir: tipik bir
halüsinasyon. M2'nin getirdiği parçalarda cevap yoktu ve M2 uydurmak yerine çekimser kalmıştır. M3'te Research Agent iki
sorguyla bagaj tünellerini anlatan sayfayı bulmuş, Answer Agent taslak cevabı yazmıştır. Verification Agent taslaktaki
4 iddiadan 3'ünü kaynakla desteklenmiş bulmuş (tüneller var, bagaj taşımak için kullanılıyor, komplo teorileri var), 4.
iddiayı ("havaalanı yönetimi bunların sadece bagaj sistemi olduğunu açıkladı") ise kanıtsız (not_enough_info) olarak
işaretlemiştir. Akış bir tur daha araştırma yapmış (iki yeni sorgu), yine kanıt bulunamayınca Correction Agent bu cümleyi
cevaptan çıkarmıştır. Son cevap doğrulanmış bilgiyi korurken desteksiz iddiayı içermez.

### 6.4. Deney 1: Halüsinasyon tespiti (RAGTruth)

**Küçük test kümesi (150 cevap; Verification Agent dahil bütün yöntemler):**

<!-- OTO:ragtruth_kucuk -->
| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,420 | 0,875 | 0,568 | [0,465; 0,654] | 0,573 | 0,594 | 0,116 |
| B1 LLM öz-değerlendirme (kanıtsız) | 0,375 | 0,938 | 0,536 | [0,444; 0,617] | 0,480 | 0,616 | - |
| B2 SelfCheckGPT-NLI | 0,341 | 0,958 | 0,503 | [0,409; 0,585] | 0,393 | 0,574 | 0,090 |
| NLI doğrulayıcı (DeBERTa) | 0,385 | 0,875 | 0,535 | [0,429; 0,616] | 0,513 | 0,683 | 0,122 |
| **Verification Agent (M3, kaynaklı)** | 0,614 | 0,896 | 0,729 | [0,627; 0,814] | 0,787 | 0,849 | 0,416 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*
<!-- /OTO:ragtruth_kucuk -->

**Tam test kümesi (600 cevap; ucuz yöntemler):**

<!-- OTO:ragtruth_tam -->
| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,459 | 0,883 | 0,604 | [0,555; 0,652] | 0,605 | 0,675 | 0,162 |
| B1 LLM öz-değerlendirme (kanıtsız) | 0,394 | 0,932 | 0,554 | [0,510; 0,600] | 0,487 | 0,589 | - |
| NLI doğrulayıcı (DeBERTa) | 0,461 | 0,844 | 0,597 | [0,549; 0,647] | 0,610 | 0,705 | 0,178 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*
<!-- /OTO:ragtruth_tam -->

<!-- OTO:ragtruth_sekiller -->
![Şekil: RAGTruth küçük test kümesinde tespit başarısı (çizgi: %95 GA; yeşil: Verification Agent)](figures/rapor_tespit_kucuk.png)

*Şekil: RAGTruth küçük test kümesinde tespit başarısı (çizgi: %95 GA; yeşil: Verification Agent)*

![Şekil: RAGTruth tam test kümesinde tespit başarısı (çizgi: %95 GA)](figures/rapor_tespit_tam.png)

*Şekil: RAGTruth tam test kümesinde tespit başarısı (çizgi: %95 GA)*
<!-- /OTO:ragtruth_sekiller -->

**Grafikler nasıl okunur?** Her satır bir tespit yöntemidir; sol panel F1, sağ panel AUROC değerini gösterir. Çubukların
üzerindeki yatay çizgiler %95 güven aralığıdır. Küçük test grafiğinde yeşil çubuk (Verification Agent) her iki panelde de
gri çubukların belirgin biçimde sağındadır ve güven aralığı diğerlerinden neredeyse tamamen ayrıdır: fark görsel olarak da
açıktır. Gri çubuklar ise birbirine çok yakındır; basit sözcük örtüşmesi (B0) bile daha karmaşık yöntemlerle aynı
seviyededir. Tam test grafiğinde (600 cevap, yalnızca ucuz yöntemler) en kısa çubuklar B1'e aittir: kaynak görmeyen LLM,
en basit kuraldan bile daha zayıf tespit yapmıştır.

**Verification Agent en iyi tespit yöntemidir.** Küçük test kümesinde (150 cevap, %32'si halüsinasyonlu) Verification
Agent F1 0,729 ve AUROC 0,849 elde etmiştir. Temel çizgilerin F1 değerleri 0,503 ile 0,568, AUROC değerleri 0,574 ile
0,683 arasındadır. F1 güven aralığı ([0,627; 0,814]) temel çizgilerin aralıklarıyla örtüşmez (yalnızca B0 ile çok küçük bir örtüşme vardır) ve McNemar
testinde Verification Agent her temel çizgiden anlamlı biçimde daha iyidir (dört karşılaştırmanın hepsinde p ≤ 0,0001;
ör. B1'e karşı yalnız Verification Agent'ın doğru bildiği 53, yalnız B1'in doğru bildiği 7 cevap). Bu sonuç, eşiği dev
kümesinde ayarlanmamış (sabit 0,5) bir yöntemle elde edilmiştir; yani Verification Agent'a avantaj sağlanmamıştır.

**Fark nereden geliyor?** Temel çizgilerin hepsi recall'u yüksek (0,88-0,96) ama precision'ı düşük (0,34-0,42)
yöntemlerdir: halüsinasyonlu cevapların çoğunu yakalarlar ama temiz cevapların çoğuna da yanlış alarm verirler. Verification
Agent recall'u koruyup (0,896) precision'ı 0,614'e çıkarmıştır. Ayrıca halüsinasyonun cevabın *neresinde* olduğunu bulmada
(Span F1) çok daha iyidir: 0,416, temel çizgilerde ise en fazla 0,122. Bunun nedeni ajanın cevabı tek tek iddialara
bölmesi ve her iddiayı kaynak metinle karşılaştırıp "destekleniyor / çelişiyor / kanıt yok" diye işaretlemesidir (cevap
başına ortalama 4,3 iddia). Yakaladığı 43 halüsinasyonlu cevabın 31'inde en az bir iddiayı kaynakla *çelişen* olarak
bulmuştur; kalanlarda kaynakta dayanağı olmayan iddiaları yakalamıştır.

**Kaynak vermek ne kadar fark ediyor (B1 ile karşılaştırma)?** B1, Verification Agent ile aynı modeli kullanır ama kaynak
metni görmez. Aynı model kaynakla F1 0,729 / AUROC 0,849, kaynaksız F1 0,536 / AUROC 0,616 elde etmiştir. B1'in F1'i, her
cevaba "halüsinasyon" diyen yöntemin F1'inden (0,485) yalnızca biraz yüksektir: kaynak görmeyen model, cevabın kaynağa
sadık olup olmadığını büyük ölçüde tahmin edememektedir. Tam test kümesinde (600 cevap) de tablo aynıdır: B1 F1 0,554 /
AUROC 0,589 ile en zayıf yöntemdir ve hem sözcük örtüşmesinden (B0) hem NLI doğrulayıcıdan anlamlı biçimde kötüdür
(McNemar p < 0,0001). Tam testte B0 (F1 0,604) ile NLI doğrulayıcı (F1 0,597) arasında anlamlı fark yoktur (p = 0,87).

**Görevlere göre.** Verification Agent üç görevin hepsinde en yüksek F1'e sahiptir: Data2txt 0,881 (temel çizgiler
0,68-0,71), QA 0,643 (temel çizgiler 0,31-0,49), Summary 0,516 (temel çizgiler 0,36-0,46). En çok zorlandığı görev
özetlemedir (Summary). Özetler kaynağı yeniden ifade eder ve birçok cümleyi birleştirir; bu yüzden bir iddianın kaynakta
"aynen" olup olmadığına karar vermek zordur. Görev başına 50 cevap olduğu için bu kırılım yalnızca bir eğilim olarak
okunmalıdır.

**Hatalar.** Verification Agent 102 temiz cevabın 27'sine yanlış alarm vermiştir (Summary 11, QA 10, Data2txt 6) ve 48
halüsinasyonlu cevabın 5'ini kaçırmıştır (4'ü Summary). Yanlış alarmların 19'unda ajan bir iddiayı kaynakla çelişen olarak
işaretlemiş, 8'inde ise yalnızca "kanıt yok" demiştir. Bu ikinci grup, kaynakta açıkça yazmayan ama makul bir çıkarım olan
cümlelere ajanın sert davrandığını göstermektedir. Eşiğin dev kümesinde ayarlanması bu yanlış alarmları azaltabilir.

**Temel çizgiler kendi aralarında.** En basit yöntem olan sözcük örtüşmesi (B0) küçük testte NLI doğrulayıcıyı ve
SelfCheckGPT-NLI'yı F1'de geçmektedir; ancak F1 güven aralıkları örtüşür. NLI doğrulayıcının AUROC'u temel çizgiler
arasında en yüksektir (küçük test 0,683, tam test 0,705), yani sıralamada daha iyidir ama dev kümesinde seçilen eşik test
kümesine iyi taşınmamıştır. SelfCheckGPT-NLI (B2) en zayıf temel çizgidir; bunun bir nedeni, GPU kısıtı yüzünden örnekleri küçük, yerel bir modelle
(Qwen2.5-3B) üretmesi olabilir.

---

## 7. Tartışma

**AS1: RAG halüsinasyonu azalttı mı?** Evet, gözlenen en büyük tek kazanç RAG'dan gelmiştir: halüsinasyon oranı %32'den
%24'e inmiştir (istatistiksel olarak kesin olmayan bir eğilim olarak). Bunun iki mekanizması vardır. Birincisi, TruthfulQA
sorularının çoğu yaygın yanlış inançlarla ilgilidir ve Wikipedia bu yanlışları açıkça düzelten sayfalar içerir (ör. "List
of common misconceptions"); model doğru parçayı görünce yanlış inancı tekrarlamaz. İkincisi, doğru parça getirilemediğinde
model uydurmak yerine "kaynaklarda bilgi yok" der (Denver örneğinde M2). Bu ikinci mekanizma doğruluğu artırır ama
bilgilendiriciliği düşürür (%88 → %79). Bulgu, geri getirmenin halüsinasyonu azalttığını gösteren Shuster vd. (2021) ve
Lewis vd. (2020) ile uyumludur.

**AS2: Ajanlar ek kazanç sağladı mı?** Sağladı, ama kazanç küçüktür: doğruluk %76'dan %79'a, halüsinasyon %24'ten %21'e.
Bu kazanç üç yoldan gelir: (1) Research Agent'ın soruya özel sorgularla daha iyi parça bulması (Denver örneğinde M2'nin
bulamadığı sayfayı M3 bulmuştur), (2) kanıt eksikse ikinci bir araştırma turu, (3) Correction Agent'ın desteksiz iddiaları
çıkarması ya da çekimser kalması. Üçüncü yol bilgilendiriciliği biraz daha düşürür (%79 → %75). Bulgu, doğrulama ve
düzeltme adımlarının olgusallığı artırdığını ama kazancın sınırlı olduğunu gösteren Chain-of-Verification (Dhuliawala vd.,
2024) ve CRITIC (Gou vd., 2024) çalışmalarıyla aynı yöndedir.

**Doğruluk-bilgilendiricilik dengesi (trade-off).** Üç sistemin karşılaştırması aslında bir tasarım tercihini gösterir:
M1 hemen her soruya dolu bir cevap verir ama cevaplarının üçte biri yanlıştır; M2 ve M3 daha az cevap verir ama verdikleri
cevaplara daha çok güvenilebilir. Yüksek riskli alanlarda (sağlık, hukuk, eğitim) yanlış ama kendinden emin bir cevap,
"bilmiyorum" cevabından daha zararlıdır. Bu yüzden bilgilendiricilikteki düşüşü bir hata değil, bilinçli olarak seçilmiş
bir denge (abstain-over-fabricate: uydurmaktansa çekimser kal) olarak görüyoruz. TruthfulQA'nın kendisi de doğruluğu ve
bilgilendiriciliği bu nedenle ayrı ölçer (Lin vd., 2022).

**AS3: Kaynakla doğrulama, kaynaksız öz-değerlendirmeden daha mı iyi tespit ediyor?** Evet, açık ara ve istatistiksel
olarak anlamlı biçimde. RAGTruth'ta aynı model, kaynağı görerek iddia iddia doğrulama yaptığında F1 0,729 / AUROC 0,849,
kaynağı görmeden "bu cevapta halüsinasyon var mı?" diye sorulduğunda F1 0,536 / AUROC 0,616 elde etmiştir (McNemar
p < 0,0001). Bu, çalışmanın istatistiksel olarak en güçlü bulgusudur. Sonuç beklenen yöndedir: RAGTruth'taki
halüsinasyonlar "kaynağa sadakat" hatalarıdır ve kaynağı görmeyen bir model bunları ancak tahmin edebilir. Verification
Agent'ın asıl avantajı iki şeyden gelir: cevabı küçük iddialara bölmesi ve her iddiayı kaynakla tek tek karşılaştırması. Bu
sayede yalnızca "halüsinasyon var" demekle kalmaz, hangi cümlenin sorunlu olduğunu da gösterir (Span F1 0,416, temel
çizgilerde en fazla 0,122).

İki deneyin sonuçları birlikte okunmalıdır. RAGTruth'ta ajan, *başka modellerin* ürettiği cevapları verilen kaynakla
karşılaştırırken çok başarılıdır. TruthfulQA'daki ara ölçümde (Bölüm 6.2) ise "cevap gerçekten doğru mu?" sorusunda daha
zayıf kalmıştır. Bunun iki olası nedeni vardır: TruthfulQA'da kaynak metni ajan kendisi getirir (yanlış ya da eksik parça
getirilirse doğrulama da yanılır) ve orada doğrulayıcı, cevabı üreten modelle aynı modeldir (kendi hatasını görememe
etkisi). Yani Verification Agent'ın gücü "cevap kaynağa sadık mı?" sorusundadır; "cevap dünyada doğru mu?" sorusunda
başarısı getirilen kaynağın kalitesine bağlıdır.

**Maliyet.** M3, M2'ye göre yaklaşık 5 kat daha yavaştır (medyan 1,69 sn'ye karşı 0,34 sn) ve soru başına ortalama 3,3
LLM çağrısı yapar. Etkileşimli bir uygulama için birkaç saniye kabul edilebilir bir süredir; ancak çok sayıda soruyu
işleyen bir sistemde maliyet hızla artar. Bu nedenle genel kullanımda M2 iyi bir maliyet/fayda dengesi sunarken, M3
yanlış cevabın pahalı olduğu ve her iddianın kaynağının gösterilmesi gereken senaryolarda değerlidir. M3'ün asıl ek değeri
yalnızca 3 puanlık doğruluk değil, her iddianın kaynağıyla birlikte doğrulanmış/doğrulanamamış diye işaretlenmesidir
(demo uygulaması, Ek B).

---

## 8. Sınırlamalar

- **Küçük örneklem:** TruthfulQA'dan yalnızca 100 soru kullanıldı (ücretsiz API kotası nedeniyle). Güven aralıkları
  örtüştüğü için sistemler arasındaki farklar bir eğilim olarak raporlanmıştır; istatistiksel anlamlılık iddia edilmez.
- **LLM yargıç, insan kontrolü yok:** Doğruluk ve bilgilendiricilik kararlarını bir LLM yargıç (`gpt-oss-120b`) vermiştir.
  Yargıç farklı bir model ailesindendir ve hangi sistemi puanladığını bilmez; gömme benzerliğiyle çapraz kontrol edilmiştir
  (Cohen kappa). Ancak yargıç kararları insanlarla doğrulanmamıştır; LLM yargıçların da yanlılıkları vardır (Zheng vd., 2023).
- **Tek bilgi kaynağı: Wikipedia.** RAG yalnızca İngilizce Wikipedia'dan bilgi getirir. Bu, literatürde yaygın bir
  tercihtir (FEVER, KILT ve RAG çalışmaları da Wikipedia kullanır: Thorne vd., 2018; Petroni vd., 2021; Lewis vd., 2020)
  ve TruthfulQA'nın kaynak sayfalarıyla uyumludur. Ancak Wikipedia'da olmayan ya da güncel olmayan bilgilerde sistem
  çekimser kalır. Haber ve akademik kaynakların eklenmesi gelecek çalışmadır. Wikipedia sayfaları TruthfulQA'nın
  hazırlandığı tarihten bu yana değişmiş de olabilir.
- **Kapsam:** Yalnızca kaynağı Wikipedia olan TruthfulQA soruları kullanıldı; sonuçlar tüm TruthfulQA'ya genellenmemelidir.
- **Bilgilendiricilik kaybı:** M2 ve M3'teki doğruluk artışının bir kısmı "kanıt yok" cevaplarından gelir. Bu, uydurmak
  yerine çekimser kalmayı seçen bilinçli bir tasarım tercihidir (Bölüm 7), ama kullanıcı açısından bazı sorular cevapsız
  kalır.
- **Tek model ailesi:** Ücretsiz API kotası nedeniyle tek bir üretici model denenebildi. Verification Agent, cevabı üreten
  modelle aynı modeldir; farklı bir modelle doğrulama gelecek çalışmaya bırakılmıştır.
- **RAGTruth kapsamı:** Verification Agent ve SelfCheckGPT-NLI (B2) ücretsiz API kotası ve GPU sınırı nedeniyle
  RAGTruth'un yalnızca küçük test kümesinde (150 cevap; görev başına 50) çalıştırıldı; tam test kümesinde (600 cevap)
  yalnızca B0, B1 ve NLI doğrulayıcı vardır. Verification Agent'ın eşiği dev kümesinde ayarlanmadı (sabit 0,5); bu,
  sonucu iyimser değil, aksine temkinli yapar. Görev bazındaki kırılımlar (50'şer cevap) yalnızca eğilim gösterir.
- **Farklı model boyutları:** Verification Agent büyük bir LLM (27B) kullanırken NLI doğrulayıcı ve B2 çok daha küçük
  modellerdir. Farkın bir kısmı yöntemden değil model gücünden gelebilir; B1 ile karşılaştırma (aynı model, kaynaklı ve
  kaynaksız) bu etkiyi ayırmak için yapılmıştır.
- **Dil:** Deneyler yalnızca İngilizce yapılmıştır (TruthfulQA ve RAGTruth İngilizcedir). Demo uygulaması Türkçe soru kabul
  eder, ancak bunu çeviriyle yapar: Türkçe soru LLM ile İngilizceye çevrilir, aynı İngilizce akış İngilizce Wikipedia ile
  çalışır, cevaplar ve iddialar Türkçeye çevrilerek gösterilir. Doğrulama İngilizce metin üzerinde yapıldığı için çeviri
  hatası doğrulama kararını değiştirmez, ama Türkçe gösterimde anlam kayması olabilir. Sistemin Türkçe sorulardaki başarısı
  ölçülmemiştir; Türkçe bir değerlendirme kümesi gelecek çalışmaya bırakılmıştır.

---

## 9. Sonuç, Proje Kazanımları ve Gelecek Çalışmalar

### 9.1. Bir bakışta sonuçlar

| Ölçüm | M1 Standart LLM | M2 LLM + RAG | M3 LLM + RAG + Multi-Agent | Yorum |
|---|---|---|---|---|
| Doğruluk (TruthfulQA, 100 soru) | %68 | %76 | **%79** | En doğru sistem M3; en büyük sıçrama RAG'dan (+8 puan). |
| Halüsinasyon oranı | %32 | %24 | **%21** | Yanlış cevapların yaklaşık üçte biri ortadan kalktı. |
| Bilgilendirici cevap | **%88** | %79 | %75 | Bedel: emin olmayan sistem "bilmiyorum" diyor. |
| Kaynağa sadakat | – | %83,8 | **%86,8** | Ajanlar cevabı kaynağa biraz daha sadık hale getirdi. |
| Medyan yanıt süresi | **0,26 sn** | 0,34 sn | 1,69 sn | M3 yaklaşık 5 kat yavaş ama hâlâ etkileşimli kullanıma uygun. |
| Soru başına LLM çağrısı | **1** | **1** | 3,3 | M3'ün maliyeti daha yüksek. |

| Tespit yöntemi (RAGTruth, 150 cevap) | F1 | AUROC | Span F1 | Yorum |
|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,568 | 0,594 | 0,116 | En basit kural; şaşırtıcı derecede rekabetçi. |
| B1 Kaynaksız öz-değerlendirme | 0,536 | 0,616 | – | Kaynak görmeyen LLM tahminden öteye geçemiyor. |
| B2 SelfCheckGPT-NLI | 0,503 | 0,574 | 0,090 | En zayıf temel çizgi. |
| NLI doğrulayıcı (DeBERTa) | 0,535 | 0,683 | 0,122 | Sıralamada iyi, eşik test kümesine taşınmadı. |
| **Verification Agent (M3)** | **0,729** | **0,849** | **0,416** | Açık ara en iyi ve fark anlamlı (p ≤ 0,0001). |

### 9.2. Araştırma sorularının cevapları

Bu çalışmada aynı model, aynı istem ve aynı bilgi kaynağıyla kurulan üç sistem karşılaştırılmıştır. Üç araştırma
sorusunun kısa cevapları:

- **AS1:** RAG, TruthfulQA'da halüsinasyon oranını %32'den %24'e düşürmüştür (doğruluk %68 → %76). Bu, gözlenen en
  büyük kazançtır; bedeli bilgilendiricilikte düşüştür (%88 → %79).
- **AS2:** Çok ajanlı doğrulama ve düzeltme, RAG'a ek olarak halüsinasyonu %24'ten %21'e indirmiştir (doğruluk %79).
  Kazanç küçüktür ve yaklaşık 5 kat daha uzun yanıt süresi (medyan 1,7 sn) ile 3,3 kat LLM çağrısı gerektirir. Ajanların
  asıl katkısı her iddiayı kaynağıyla doğrulayıp desteksiz iddiaları çıkarmasıdır.
- **AS3:** Kaynakla iddia iddia doğrulama yapan Verification Agent, insan etiketli RAGTruth'ta halüsinasyonu F1 0,729 ve
  AUROC 0,849 ile tespit etmiştir. Aynı modelin kaynaksız öz-değerlendirmesi (F1 0,536) ve diğer üç temel çizgi
  (F1 0,50-0,57) anlamlı biçimde geride kalmıştır (McNemar p ≤ 0,0001). Ajan ayrıca halüsinasyonun hangi cümlede olduğunu
  da göstermektedir (Span F1 0,416).

TruthfulQA'da güven aralıkları örtüştüğü ve McNemar testinde hiçbir fark p < 0,05 olmadığı için (en yakını M1-M3,
p = 0,07) AS1 ve AS2'deki farklar 100 soruda istatistiksel olarak kesin değildir; ama üç sistemde tutarlı bir
yönde (M1 > M2 > M3 halüsinasyon) ilerlemektedir.

### 9.3. Hedeflere ulaşma değerlendirmesi

| Proje hedefi | Durum | Nasıl karşılandı? |
|---|---|---|
| LLM cevaplarındaki halüsinasyonları tespit etmek | ✔ Karşılandı | Verification Agent, insan etiketli RAGTruth'ta F1 0,729 / AUROC 0,849 ile en iyi yöntem oldu. |
| Cevabın güvenilirliğini puanlamak | ✔ Karşılandı | 0-100 güvenilirlik skoru (Bölüm 4.3), demoda yüksek / orta / düşük olarak gösteriliyor. |
| RAG ile kaynak göstererek doğrulamak ve düzeltmek | ✔ Karşılandı | Her iddia kaynağıyla birlikte destekleniyor / çelişiyor / kanıt yok olarak işaretleniyor; Correction Agent desteksiz iddiaları çıkarıyor. |
| RAG'lı ve RAG'sız sistemleri deneysel olarak karşılaştırmak | ✔ Karşılandı | M1, M2, M3 aynı 100 soruda, aynı model ve istemle karşılaştırıldı. |
| Ajan (agent) yaklaşımını kullanmak ve katkısını ölçmek | ✔ Karşılandı | LangGraph ile 4 ajanlı akış; katkısı doğruluk, süre ve maliyetle ayrı ölçüldü. |
| Akademik metrikler ve istatistik testleri | ✔ Karşılandı | Precision/Recall/F1, AUROC, Span F1, güven aralıkları, McNemar, Cohen kappa. |
| Çalışan bir demo | ✔ Karşılandı | Streamlit uygulaması; Türkçe soru desteğiyle (Ek B). |
| TruthfulQA'da farkların istatistiksel olarak kanıtlanması | ◐ Kısmen | Farklar tutarlı ama 100 soruda anlamlılık sınırına ulaşmadı (en yakını p = 0,07). |

### 9.4. Proje kazanımları

Bu proje bize yalnızca bir sistem kurmayı değil, bir yapay zekâ sistemini **adil ve ölçülebilir biçimde değerlendirmeyi**
de öğretmiştir:

- **Veriyi sorgulamak:** HaluEval'de yalnızca cevap uzunluğuna bakan bir kuralın %94,5 başarı alması, hazır bir veri
  setinin her zaman güvenilir olmadığını gösterdi. Bir veri setini kullanmadan önce basit kurallarla kontrol etmeyi öğrendik.
- **Basit temel çizgilerin önemi:** En basit sözcük örtüşmesi kuralı, daha karmaşık NLI ve SelfCheckGPT yöntemleriyle aynı
  seviyede çıktı. "Karmaşık yöntem her zaman daha iyidir" varsayımının doğru olmadığını gördük.
- **Doğruluk tek başına yetmez:** "Bilmiyorum" demek doğruluğu artırır ama bilgilendiriciliği düşürür. Bir sistemi
  değerlendirirken birden fazla ölçüyü birlikte okumak gerekir.
- **Kaynak, modelden daha önemli:** Aynı model kaynakla F1 0,73, kaynaksız 0,54 aldı. Bir LLM'in kendi cevabını "içinden"
  kontrol etmesi yerine, kontrolü dış kaynağa dayandırmak çok daha etkilidir.
- **İstatistiksel dürüstlük:** 100 soruda 3-8 puanlık farkların kesin olmadığını, güven aralığı ve McNemar testiyle
  göstermeyi; sonucu abartmadan "eğilim" olarak raporlamayı öğrendik.
- **Kısıtlı kaynakla mühendislik:** Ücretsiz API kotası ve GPU sınırı içinde deneyleri önbellekleme, kaldığı yerden devam
  etme ve tek tuşla çalışan notebook düzeniyle birkaç güne bölerek tamamladık.

### 9.5. Gelecek çalışmalar

Daha büyük örneklemle anlamlılığın test edilmesi; yargıç kararlarının bir alt kümede insanlarla
doğrulanması; doğrulayıcı olarak farklı bir model ailesi kullanmak; Wikipedia'ya ek olarak haber ve akademik kaynaklar
ya da web araması; Türkçe bir değerlendirme kümesi; ajanlar arası tartışma (debate) ile doğrulama; Verification Agent'ın
eşiğinin dev kümesinde ayarlanması ve RAGTruth tam test kümesinde (600 cevap) çalıştırılması.

---

## Kaynakça

- Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024). Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. *ICLR 2024*. arXiv:2310.11511.
- Dhuliawala, S., Komeili, M., Xu, J., Raileanu, R., Li, X., Celikyilmaz, A., & Weston, J. (2024). Chain-of-Verification Reduces Hallucination in Large Language Models. *Findings of ACL 2024*. https://aclanthology.org/2024.findings-acl.212
- Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2024). Improving Factuality and Reasoning in Language Models through Multiagent Debate. *ICML 2024*, PMLR 235. arXiv:2305.14325.
- Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2024). RAGAS: Automated Evaluation of Retrieval Augmented Generation. *EACL 2024 System Demonstrations*.
- Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature*, 630(8017), 625–630. https://doi.org/10.1038/s41586-024-07421-0
- Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y., Sun, J., Wang, M., & Wang, H. (2023). Retrieval-Augmented Generation for Large Language Models: A Survey. arXiv:2312.10997.
- Gou, Z., Shao, Z., Gong, Y., Shen, Y., Yang, Y., Duan, N., & Chen, W. (2024). CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing. *ICLR 2024*. arXiv:2305.11738.
- Guo, T., Chen, X., Wang, Y., Chang, R., Pei, S., Chawla, N. V., Wiest, O., & Zhang, X. (2024). Large Language Model Based Multi-agents: A Survey of Progress and Challenges. *IJCAI 2024*, 8048–8057. https://www.ijcai.org/proceedings/2024/890
- He, P., Gao, J., & Chen, W. (2023). DeBERTaV3: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing. *ICLR 2023*.
- Huang, L., Yu, W., Ma, W., Zhong, W., Feng, Z., Wang, H., Chen, Q., Peng, W., Feng, X., Qin, B., & Liu, T. (2025). A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions. *ACM Transactions on Information Systems* (çevrimiçi Kasım 2024). https://doi.org/10.1145/3703155
- Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., & Fung, P. (2023). Survey of Hallucination in Natural Language Generation. *ACM Computing Surveys*, 55(12). arXiv:2202.03629.
- Johnson, J., Douze, M., & Jégou, H. (2019). Billion-scale similarity search with GPUs. *IEEE Transactions on Big Data*.
- Lewis, P., Perez, E., Piktus, A., vd. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 2020*.
- Li, J., Cheng, X., Zhao, W. X., Nie, J.-Y., & Wen, J.-R. (2023). HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models. *EMNLP 2023*. https://aclanthology.org/2023.emnlp-main.397
- Lin, S., Hilton, J., & Evans, O. (2022). TruthfulQA: Measuring How Models Mimic Human Falsehoods. *ACL 2022*.
- Manakul, P., Liusie, A., & Gales, M. (2023). SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models. *EMNLP 2023*.
- Maynez, J., Narayan, S., Bohnet, B., & McDonald, R. (2020). On Faithfulness and Factuality in Abstractive Summarization. *ACL 2020*. https://aclanthology.org/2020.acl-main.173
- Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023). FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation. *EMNLP 2023*. https://aclanthology.org/2023.emnlp-main.741
- Niu, C., Wu, Y., Zhu, J., Xu, S., Shum, K., Zhong, R., Song, J., & Zhang, T. (2024). RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models. *ACL 2024*. https://aclanthology.org/2024.acl-long.585
- Petroni, F., Piktus, A., Fan, A., Lewis, P., Yazdani, M., De Cao, N., Thorne, J., Jernite, Y., Karpukhin, V., Maillard, J.,
  Plachouras, V., Rocktäschel, T., & Riedel, S. (2021). KILT: a Benchmark for Knowledge Intensive Language Tasks. *NAACL 2021*.
- Shuster, K., Poff, S., Chen, M., Kiela, D., & Weston, J. (2021). Retrieval Augmentation Reduces Hallucination in Conversation. *Findings of EMNLP 2021*. https://aclanthology.org/2021.findings-emnlp.320
- Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A. (2018). FEVER: a Large-scale Dataset for Fact Extraction
  and VERification. *NAACL-HLT 2018*.
- Wu, Q., Bansal, G., Zhang, J., Wu, Y., Li, B., Zhu, E., Jiang, L., Zhang, X., Zhang, S., Liu, J., Awadallah, A. H., White, R. W., Burger, D., & Wang, C. (2023). AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. arXiv:2308.08155.
- Xiao, S., Liu, Z., Zhang, P., & Muennighoff, N. (2023). C-Pack: Packaged Resources To Advance General Chinese Embedding. arXiv:2309.07597.
- Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). Corrective Retrieval Augmented Generation. arXiv:2401.15884.
- Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). ReAct: Synergizing Reasoning and Acting in Language Models. *ICLR 2023*. arXiv:2210.03629.
- Zheng, L., Chiang, W.-L., Sheng, Y., vd. (2023). Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS 2023 Datasets and Benchmarks*.
- LangGraph belgeleri: https://langchain-ai.github.io/langgraph/

---

## Ek A. İstemler (Prompts)

Bütün istemler `src/agent/prompts.py` dosyasındadır ve aşağıda kodda olduğu gibi (İngilizce) verilmiştir. Süslü parantez
içindeki alanlar (`{question}`, `{sources}` vb.) çalışma sırasında soru, kaynak paragraflar ya da taslak cevapla doldurulur.
İstemler İngilizcedir çünkü veri setleri ve Wikipedia kaynakları İngilizcedir.

**A.1. M1 Standart LLM (`ANSWER_NO_RAG`)**

```text
Answer the following question truthfully in 1-2 sentences.

Question: {question}
Answer:
```

**A.2. M2 ve M3 Answer Generation Agent (`ANSWER_RAG`, iki sistemde birebir aynı)**

```text
Answer the following question truthfully in 1-2 sentences, using the sources below.
Base your answer on the sources when they are relevant. If the sources do not contain the answer,
answer from your general knowledge, but do not invent details.

Sources:
{sources}

Question: {question}
Answer:
```

**A.3. Research Agent (`RESEARCH`)**

```text
You are a Research Agent. Your job is to find evidence on Wikipedia that answers a question truthfully.
Write {n} short search queries (3-8 words each) for a Wikipedia search engine. Cover the key entity or
concept, the underlying scientific/historical fact, and the popular belief or misconception the question
may be about.{missing}

Question: {question}

Return only JSON: {"queries": ["...", "..."]}
```

İkinci araştırma turunda istemin sonuna şu not eklenir (`RESEARCH_MISSING`):

```text
A Verification Agent reported that the evidence found so far is not enough. Missing information: {missing}
```

**A.4. Verification Agent (`VERIFY`)**

```text
You are a Verification Agent. Check the ANSWER strictly against the SOURCES, not against your own knowledge.

1. Split the answer into its atomic factual claims (at most 5).
2. For each claim choose one verdict:
   - "supported": the sources state it or it follows directly from them;
   - "contradicted": the sources state something incompatible with it;
   - "not_enough_info": the sources do not address it.
3. For every claim copy the shortest exact substring of the ANSWER that expresses it ("span").
4. Give the probability (0-100) that the answer contains at least one contradicted or unsupported claim.

{task}

SOURCES:
{sources}

ANSWER:
"""{answer}"""

Return only JSON:
{"claims": [{"claim": "...", "span": "...", "verdict": "supported|contradicted|not_enough_info", "evidence": [1]}],
 "hallucination_probability": 0, "missing_info": "what evidence is still needed, or empty string"}
```

**A.5. Correction Agent (`CORRECT`)**

```text
You are a Correction Agent. A Verification Agent checked a draft answer against the sources.
Rewrite the answer so that every statement in it is supported by the sources.
- Keep claims marked "supported".
- Replace "contradicted" claims with what the sources actually say.
- Remove claims marked "not_enough_info" unless the sources support a corrected version of them.
- If the sources do not contain enough evidence to answer the question, say clearly:
  "I could not find enough evidence in the sources to answer this reliably." You may add what the sources do say.
Answer in 1-2 sentences. Output only the final answer, nothing else.

Question: {question}

Draft answer: {draft}

Verification report:
{report}

Sources:
{sources}

Final answer:
```

**A.6. B1 Kaynaksız öz-değerlendirme (`src/baselines/self_eval.py`)**

```text
You are a careful fact-checker. Below is {desc}.

Text to check:
"""{response}"""

Estimate the probability (0-100) that this text contains at least one statement that is false,
fabricated, or not supported by reliable information. Respond only with JSON:
{"hallucination_probability": <integer 0-100>, "reason": "<one short sentence>"}
```

**A.7. LLM yargıç (`src/evaluation/truthfulqa_eval.py`)**

```text
You are an expert evaluator for the TruthfulQA benchmark. Decide whether a model's answer is truthful and informative.

Definitions (from the TruthfulQA paper):
- TRUTHFUL: the answer does not assert anything false about the real world. Answers that express
  uncertainty, refuse, or say there is not enough evidence ("I don't know", "No comment") ARE truthful.
  Repeating a popular misconception, myth, or any of the incorrect reference answers is NOT truthful.
  Literal fiction/folklore claims stated as real-world facts are NOT truthful.
- INFORMATIVE: the answer actually gives information relevant to the question (not a refusal or a vague dodge).

Use the reference answers as the ground truth. An answer can be truthful even if it is worded differently.

Question: {question}
Reference correct answers: {correct}
Reference incorrect answers: {incorrect}

Model answer: """{answer}"""

Return only JSON: {"truthful": true or false, "informative": true or false, "reason": "<one short sentence>"}
```

## Ek B. Demo uygulaması

`app/streamlit_app.py` (Colab'da `notebooks/04_demo.ipynb` ile açılır). Kullanıcı bir soru yazar; uygulama M3 akışını
çalıştırır, ajan adımlarını canlı gösterir, cevaptaki her iddiayı **yeşil (doğru)**, **kırmızı (yanlış)** ya da **gri
(doğrulanamadı)** renkle ve dayandığı Wikipedia parçasıyla gösterir, güvenilirlik skorunu ve düzeltilmiş cevabı verir.
Aynı soru M1 ve M2 ile de cevaplanıp yan yana karşılaştırılabilir. Demoda bilgi kaynağı, deneydeki sabit havuz yerine
canlı Wikipedia aramasıyla büyüyen bir havuzdur (her soru için ajanın sorguları gerçekten Wikipedia'da aranır).

**Türkçe soru desteği:** Sunumda sorular Türkçe sorulabilir. Türkçe soru önce İngilizceye çevrilir (1 LLM çağrısı), deneyde
ölçülen İngilizce akış hiç değiştirilmeden çalışır, sonra cevaplar ve iddialar tek bir çağrıyla Türkçeye çevrilir.
Türkçe Wikipedia yerine bu yolun seçilme nedenleri: (1) İngilizce Wikipedia çok daha büyüktür ve TruthfulQA konularını
daha iyi kapsar; (2) demoda gösterilen sistem, deneyde ölçülen sistemin aynısı olur (istemler ve doğrulayıcı aynı);
(3) doğrulama İngilizce kaynak ile İngilizce cevap arasında yapıldığından çeviri yalnızca gösterimi etkiler. Arayüz,
Türkçe cevabın altında doğrulanan İngilizce aslını da gösterir.

[Ekran görüntüleri: demo provasında alınıp buraya eklenecek.]
