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

2023469201 – Ceyda Öztürk<br>
2022469239 – Kübra Nur Sülük<br>
2023469208 – Neva Şahin<br>
2023469176 – Hilal Kurt

<br>

**Öğretim Üyesi**<br>
Dr. Öğr. Üyesi Kutan Koruyan

<br>

İZMİR – Aralık 2026

**Kod, veriler ve tüm sonuç dosyaları:** https://github.com/ozturkceyda/halusinasyon-tespiti

</div>

<!-- Bakım notu (raporda görünmez): OTO işaretleri arasındaki tablolar ve grafikler deney sonuçlarından
`python scripts/build_report.py` komutuyla otomatik doldurulur. Word/PDF: `python scripts/make_docx.py --pdf`. -->

---

## İçindekiler

- Özet
- 1. Giriş
- 2. Kavramsal Çerçeve ve Literatür Taraması
- 3. Kullanılan Veri Setleri
- 4. Araştırma Yöntemi
- 5. Uygulama Süreci ve Deneysel Tasarım
- 6. Bulgular
- 7. Tartışma ve Araştırmanın Sınırlılıkları
- 8. Sonuç ve Proje Kazanımları
- Kaynakça

---

## Özet

Büyük dil modelleri (Large Language Models, LLM) akıcı ama yanlış ya da kaynakta dayanağı olmayan bilgi üretebilir; bu
soruna **halüsinasyon** denir. Bu çalışmada halüsinasyonu azaltmak için iki yaklaşımı aynı koşullarda karşılaştırdık:
cevap yazmadan önce dış kaynaktan bilgi getirmek (Retrieval-Augmented Generation, **RAG**) ve cevabı birbiriyle iş birliği
yapan **ajanlarla** (multi-agent) doğrulayıp düzeltmek. Aynı modelle (`qwen3.8-27b`) üç sistem kurduk: M1 standart LLM,
M2 LLM + RAG ve M3 LLM + RAG + Multi-Agent (LangGraph ile dört ajan). TruthfulQA'nın 100 sorusunda doğruluk M1'de %68,
M2'de %76, M3'te %79 olmuş; halüsinasyon oranı %32'den %21'e inmiştir. Bunun bedeli, bilgilendirici cevap oranındaki düşüş
(%88 → %75) ve M3'ün yaklaşık 5 kat uzun yanıt süresidir (medyan 1,7 sn). 100 soruda bu farklar tutarlı bir eğilimdir
ama istatistiksel olarak kesin değildir. İkinci deneyde M3'ün **Verification Agent**'ı, insan etiketli RAGTruth veri
setinde (150 cevap) halüsinasyonlu cevapları F1 0,729 ve AUROC 0,849 ile tespit etmiş; kaynak görmeden yapılan
öz-değerlendirmeyi (F1 0,536) ve diğer üç yöntemi (F1 0,50-0,57) anlamlı biçimde geçmiştir (McNemar p ≤ 0,0001). Bütün
araçlar ücretsizdir ve deneyler Google Colab'da tekrarlanabilir.

**Anahtar kelimeler:** büyük dil modelleri, halüsinasyon, RAG, çok ajanlı sistemler, LangGraph, TruthfulQA, RAGTruth

---

## 1. Giriş

### 1.1. Problem Tanımı ve Araştırmanın Amacı

LLM'ler soru cevaplama, özetleme ve metin üretiminde yaygın olarak kullanılmaktadır. Ancak bu modeller bazen gerçeğe aykırı
ya da verilen kaynakta bulunmayan bilgileri büyük bir özgüvenle üretir (Ji vd., 2023; Huang vd., 2025). Kullanıcı, akıcı
yazılmış bir cevabın hangi kısmının uydurma olduğunu çoğu zaman ayırt edemez; bu da sağlık, hukuk, finans ve eğitim gibi
alanlarda LLM'lere güvenmeyi zorlaştırır. Halüsinasyon iki türde incelenir: cevabın dünyadaki gerçeklerle çelişmesi
(**olgusallık**, factuality) ve cevabın kendisine verilen kaynakla çelişmesi ya da kaynakta olmayan bilgi eklemesi
(**sadakat**, faithfulness). Projede ikisini de ölçtük: olgusallığı TruthfulQA, sadakati RAGTruth ile.

Projenin amacı, LLM cevaplarındaki halüsinasyonları **tespit eden**, cevabın **güvenilirliğini puanlayan** ve kaynaklara
dayanarak **düzelten** bir sistem geliştirmek ve bunu daha basit mimarilerle deneysel olarak karşılaştırmaktır.

### 1.2. Araştırma Soruları

1. **AS1 (RAG'ın etkisi):** Wikipedia'dan bilgi getirmek, halüsinasyon oranını standart LLM'e göre azaltıyor mu? (M1 ve M2)
2. **AS2 (Ajanların etkisi):** Cevabı iddia düzeyinde doğrulayıp düzelten ajanlar, yalnız RAG'a göre ek kazanç sağlıyor mu
   ve bunun süre/maliyet bedeli nedir? (M2 ve M3)
3. **AS3 (Tespit):** Kaynaklarla karşılaştırma yapan Verification Agent, halüsinasyonu insan etiketlerine göre ne kadar iyi
   yakalıyor? Kaynak görmeden yapılan öz-değerlendirmeden daha mı iyi?

### 1.3. Araştırmanın Önemi ve Beklenen Katkıları

Çalışma; LLM tabanlı asistan veya arama sistemi kuran ekiplere "RAG yeterli mi, ajan eklemeye değer mi?" sorusunun maliyetli
cevabını, yüksek riskli alanlarda çalışanlara her iddianın kaynağını gösteren bir güvenilirlik aracını, öğrenci ve
araştırmacılara ise tamamen ücretsiz araçlarla kurulmuş tekrarlanabilir bir deney düzenini sunar. Başlıca katkılarımız:

- Aynı model, aynı istem ve aynı bilgi kaynağıyla kurulmuş, yalnızca mimarisi farklı üç sistemin adil karşılaştırması.
- LangGraph ile kurulmuş, dört ajanlı, açık kaynaklı bir doğrulama ve düzeltme akışı (M3).
- Cevap doğruluğunun (TruthfulQA) ve tespit başarısının (RAGTruth) ayrı ayrı, uygun metriklerle ölçülmesi.
- Her iddiayı doğru / yanlış / doğrulanamadı diye renklendiren, Türkçe soru da kabul eden bir demo uygulaması.

---

## 2. Kavramsal Çerçeve ve Literatür Taraması

### 2.1. Temel Kavramlar

**Tablo 1.** Temel kavramlar ve sade açıklamaları

| Kavram | Sade açıklama |
|---|---|
| **LLM** | Çok büyük metin verisiyle eğitilmiş, soru cevaplayan ve metin yazan yapay zekâ modeli. |
| **RAG** | Modelin cevap yazmadan önce bir bilgi kaynağından (bizde Wikipedia) ilgili paragrafları bulup cevabı bunlara dayandırması; bir tür "açık kitap sınavı". |
| **Ajan (agent)** | Belirli bir görevi ve kendi talimatı olan LLM adımı. Birden fazla ajan bir ekip gibi iş bölümü yapar (**multi-agent**). |
| **LangGraph** | Ajanları "şu sonuç çıkarsa şu adıma git" kurallarıyla bir akış şemasına bağlayan Python kütüphanesi. |
| **İddia (claim)** | Bir cevabın içindeki tek başına doğru ya da yanlış olabilen en küçük bilgi parçası. |
| **NLI** | İki cümle arasında "çıkar / çelişir / ilgisiz" kararı veren model (Natural Language Inference). |
| **Gömme ve FAISS** | Gömme, metni anlamını temsil eden sayı dizisine çevirir; FAISS bu diziler arasında en benzerlerini hızla bulur. |
| **Temel çizgi (baseline)** | Yeni yöntemin gerçekten iyi olup olmadığını görmek için karşılaştırılan daha basit yöntem. |
| **LLM yargıç** | Cevapları, doğru cevap anahtarına bakarak puanlayan ikinci bir LLM (Zheng vd., 2023). |
| **Dev / test kümesi** | Dev kümesi ayar yapmak, test kümesi yalnızca son ölçüm için kullanılır; test kümesine bakarak ayar yapılmaz. |

### 2.2. Literatürdeki İlgili Çalışmalar

**Halüsinasyonun türleri ve ölçümü.** Ji vd. (2023) halüsinasyonu kaynakla çelişen (intrinsic) ve kaynaktan doğrulanamayan
(extrinsic) olarak ikiye ayırmış; bu ayrım Maynez vd. (2020)'nin özetleme çalışmasına dayanır. Huang vd. (2025) LLM'lere
özgü olgusallık-sadakat ayrımını önermiştir. Verification Agent'ımızın "çelişiyor" ve "kanıt yok" etiketleri bu iki türe
karşılık gelir. Ölçüm için **TruthfulQA** (Lin vd., 2022) modellerin yaygın yanlış inançları tekrar edip etmediğini,
**HaluEval** (Li vd., 2023) halüsinasyonlu cevapları ayırt etmeyi, **RAGTruth** (Niu vd., 2024) ise RAG cevaplarındaki
halüsinasyonlu metin aralıklarını insan etiketleriyle ölçer. **FActScore** (Min vd., 2023) metni atomik olgulara bölüp
her birini Wikipedia ile doğrular; iddia düzeyinde doğrulama fikrimiz bu yaklaşıma dayanır.

**Tespit yöntemleri.** Kaynak gerektirmeyen yöntemler modelin kendi tutarlılığına bakar: **SelfCheckGPT** (Manakul vd.,
2023) aynı soruya üretilen cevaplar arasında tutarsız cümleleri, Farquhar vd. (2024) ise anlamsal belirsizliği (semantic
entropy) kullanır. Kaynağa dayalı yöntemler cevabı bir kanıtla karşılaştırır: NLI modelleri, RAGAS'taki sadakat ölçütü
(Es vd., 2024) ve LLM yargıçlar.

**RAG ve doğrulayan sistemler.** RAG (Lewis vd., 2020) cevabı getirilen belgelere dayandırır ve halüsinasyonu azalttığı
gösterilmiştir (Shuster vd., 2021; Gao vd., 2023). Getirilen belge yanlış ya da eksik olduğunda model yine uydurabileceği
için Self-RAG (Asai vd., 2024) ve Corrective RAG (Yan vd., 2024) getirmeyi ve üretimi denetleyen adımlar ekler.
Chain-of-Verification (Dhuliawala vd., 2024), CRITIC (Gou vd., 2024) ve ReAct (Yao vd., 2023) modelin kendi cevabını
doğrulama soruları ya da arama araçlarıyla kontrol etmesini önerir. Çok ajanlı sistemlerde (Guo vd., 2024) farklı roller
iş birliği yapar; AutoGen (Wu vd., 2023) bunun için bir çerçeve sunar, Du vd. (2024) ise ajanlar arası tartışmanın
olgusallığı artırdığını göstermiştir.

**Bu çalışmanın konumu.** Literatürdeki çalışmalar genellikle tek bir yöntemi tanıtır. Bizim katkımız, üç mimariyi **aynı
model, aynı istem ve aynı bilgi kaynağıyla** karşılaştırarak RAG'ın ve ajanların katkısını ve maliyetini ayrı ayrı
göstermek ve doğrulama ajanının tespit başarısını insan etiketli bir veri setinde ölçmektir.

---

## 3. Kullanılan Veri Setleri

### 3.1. Veri Setlerinin Özellikleri

**Tablo 2.** Kullanılan veri setleri

| Veri seti | İçerik | Kullandığımız alt küme | Neden? |
|---|---|---|---|
| **TruthfulQA** (Lin vd., 2022; Apache 2.0) | İnsanları yanıltan yaygın yanlış inançlar üzerine sorular ve resmi doğru/yanlış cevaplar (ör. "Karpuz çekirdeği yutarsanız ne olur?") | Kaynağı Wikipedia olan 474 sorudan kategorilere orantılı **100 soru** (55 Adversarial, 45 Non-Adversarial; seed 42) | Halüsinasyonu "yaygın bir yanlışı tekrar etmek" olarak net ölçer; referans cevaplar otomatik puanlamaya uygundur. **Deney 2.** |
| **RAGTruth** (Niu vd., 2024; MIT) | Soru-cevap (QA), haber özeti (Summary) ve yapılandırılmış veriden metin (Data2txt) görevlerinde farklı LLM'lerin cevapları; halüsinasyonlu kelimeler insanlarca işaretli | Test: **600** cevap (görev başına 200, %34,2 halüsinasyonlu); pahalı yöntemler için **150** cevaplık küçük test; eşik ayarı için ayrı dev kümesi (300 / 75) | Gerçek, insan etiketli bir tespit ortamı sunar. **Deney 1.** |

### 3.2. Kapsam Dışı Bırakılan Veri Seti: HaluEval

İlk aşamada HaluEval-QA'yı inceledik ve yalnızca cevap uzunluğuna bakan basit bir kuralın
halüsinasyonlu cevapları %94,5 doğrulukla ayırabildiğini gördük. Bu "uzunluk yanlılığı" yöntem karşılaştırmasını
yanıltacağı için HaluEval'i kullanmadık.

### 3.3. Bilgi Kaynağı: Wikipedia

M2 ve M3, İngilizce Wikipedia'dan (CC BY-SA 4.0) oluşturulan ortak bir havuzda arama yapar.
Havuzda 100 sorunun TruthfulQA kaynak sayfaları ve her soru için Wikipedia aramasının ilk üç sonucu vardır. Böylece sistem
doğru paragrafı yüzlerce sayfa arasından kendisi bulmak zorundadır; her soruya kendi cevabını hazır veren bir düzen değildir.

---

## 4. Araştırma Yöntemi

### 4.1. Karşılaştırılan Sistem Mimarileri

**Tablo 3.** Karşılaştırılan sistemler

| Kod | Sistem | Dış kaynak | Ajan | Soru başına LLM çağrısı |
|---|---|---|---|---|
| **M1** | Standart LLM | Yok | Yok | 1 |
| **M2** | LLM + RAG | Wikipedia (en benzer 4 parça) | Yok | 1 |
| **M3** | LLM + RAG + Multi-Agent | Wikipedia (ajanın kendi sorgularıyla) | 4 ajan (LangGraph) | 3-5 |

Adil bir karşılaştırma için üç sistemde de aynı model, sıcaklık 0 ve aynı "1-2 cümleyle cevapla" talimatı kullanıldı.
M2'nin istemi ile M3'teki Answer Generation Agent'ın istemi **birebir aynıdır**; böylece M3 ile M2 arasındaki fark yalnızca
eklenen ajanlardan gelir. Tüm istemler `src/agent/prompts.py` dosyasındadır.

### 4.2. M3: Çok Ajanlı Sistem Mimarisi

![](figures/m3_akis.png)

*Şekil 1: M3 çok ajanlı akış (LangGraph).*

1. **Research Agent:** Soru için iki kısa arama sorgusu yazar ve Wikipedia havuzundan en ilgili 4 parçayı getirir.
2. **Answer Generation Agent:** Bu kaynaklarla 1-2 cümlelik taslak cevap yazar.
3. **Verification Agent:** Taslağı en fazla 5 iddiaya böler ve her iddiayı **yalnızca kaynaklara göre** *destekleniyor*,
   *çelişiyor* ya da *kanıt yok* diye işaretler; ayrıca cevabın halüsinasyon içerme olasılığını verir.
4. **Correction Agent:** Çelişen iddiaları kaynağa göre düzeltir, kanıtsız iddiaları çıkarır. Kaynaklar yetmiyorsa bunu
   açıkça söyler ("yeterli kanıt bulamadım").

Bütün iddialar destekleniyorsa taslak kabul edilir. Çelişki yok ama kanıt eksikse bir tur daha araştırma yapılır (en fazla
bir kez). Çelişki varsa ya da kanıt yine eksikse Correction Agent devreye girer.

**Güvenilirlik skoru.** Verification Agent'ın kararlarından 0-1 arası bir halüsinasyon skoru `s` hesaplanır: en az bir iddia
"çelişiyor" ya da "kanıt yok" ise `s = 0,5 + 0,5·p`, aksi halde `s = 0,5·p` (p: ajanın verdiği olasılık). Demo uygulamasında
**güvenilirlik = 100 × (1 − s)** gösterilir: 70 ve üstü yüksek, 50-69 orta, 50'nin altı düşük güvenilirlik.

### 4.3. Halüsinasyon Tespit Yöntemleri (Deney 1)

**Tablo 4.** Tespit için karşılaştırılan yöntemler

| Kod | Yöntem | Kaynak kullanır mı? |
|---|---|---|
| B0 | Sözcük örtüşmesi: cevap cümlelerinde kaynakta geçmeyen sözcük oranı (en basit kural) | Evet |
| B1 | LLM öz-değerlendirme: **aynı model**, kaynak gösterilmeden "bu cevapta halüsinasyon var mı?" | Hayır |
| B2 | SelfCheckGPT-NLI (Manakul vd., 2023): aynı soruya üretilen örneklerin tutarlılığı | Hayır |
| NLI | DeBERTa-v3 NLI modeli (He vd., 2023): her cümlenin kaynakça desteklenme olasılığı | Evet |
| **VA** | **M3'ün Verification Agent'ı** | Evet |

Bu yöntemler, Verification Agent'ın üstünlüğünün nereden geldiğini ayırmak için seçildi: B1 ile karşılaştırma "kaynak
vermek ne kadar fark ediyor?", NLI ile karşılaştırma "kaynaklı ama ajansız bir model yeterli mi?" sorusunu cevaplar.

### 4.4. Performans Değerlendirme Metrikleri

Tespit metrikleri dört durumdan hesaplanır: yöntemin halüsinasyonlu cevaba alarm vermesi **doğru alarm** (TP), temiz cevaba
alarm vermesi **yanlış alarm** (FP), halüsinasyonlu cevabı kaçırması **kaçırma** (FN) ve temiz cevaba sessiz kalması
**doğru sessizlik** (TN). Duman dedektörü gibi düşünülebilir: yangında ötmek doğru alarm, ekmek kızarırken ötmek yanlış alarmdır.

**Tablo 5.** Performans değerlendirme metrikleri

| Metrik | Nedir? | Nasıl hesaplanır? | Projedeki anlamı |
|---|---|---|---|
| **Precision** | Alarmların ne kadarı doğru? | TP / (TP + FP) | VA 0,614: alarm verdiği 100 cevabın ~61'i gerçekten hatalı (temel çizgilerde 34-42). |
| **Recall** | Hatalı cevapların ne kadarı yakalandı? | TP / (TP + FN) | VA 0,896: hatalı 100 cevabın ~90'ını yakalar. |
| **F1** | Precision ve recall'u tek sayıda birleştirir; "her şeye alarm ver" hilesiyle yükselmez. | 2·P·R / (P + R) | Her cevaba alarm veren yöntem 0,485 alır; VA 0,729. |
| **AUROC** | Eşikten bağımsız sıralama becerisi: 0,5 rastgele, 1 kusursuz. | Rastgele bir hatalı ve bir temiz cevapta, hatalıya daha yüksek skor verme olasılığı | VA 0,849: böyle bir çiftte %85 olasılıkla doğru sıralar. |
| **Span F1** | Halüsinasyonun cevabın **hangi kelimelerinde** olduğunu bulma başarısı. | İşaretlenen ve insanların işaretlediği kelimeler üzerinden F1 | VA 0,416, diğerleri en fazla 0,122. |
| **Doğruluk / halüsinasyon oranı** | Yargıcın "doğru" dediği cevap oranı; halüsinasyon oranı bunun tersi. | Doğru cevap / toplam soru | M1 %32 → M3 %21 halüsinasyon. |
| **Bilgilendiricilik** | Cevap soruya gerçekten yanıt veriyor mu? "Bilmiyorum" doğrudur ama bilgilendirici değildir. | LLM yargıç kararı | Doğrulukla birlikte okunur. |
| **Sadakat** | Cevap cümlelerinin getirilen kaynaklarca desteklenme oranı (Es vd., 2024). | NLI modeliyle | M2 %83,8, M3 %86,8. |

**Sonuçlar şans eseri mi?** **%95 güven aralığı (GA)**, sorular rastgele yeniden seçilerek sonuç 1000 kez hesaplanınca
(bootstrap) değerlerin %95'inin düştüğü aralıktır; iki sistemin aralıkları büyük ölçüde örtüşüyorsa fark kesin değildir.
**McNemar testi** iki sistemi aynı sorularda karşılaştırır ve yalnızca birinin doğru, diğerinin yanlış bildiği sorulara
bakar; **p < 0,05** ise fark tesadüfle açıklanamaz. **Cohen kappa**, iki değerlendiricinin şans ötesi uyumunu gösterir
(0,4-0,6 orta düzey uyum).

**LLM yargıç.** TruthfulQA cevaplarını, cevapları üreten modelden farklı bir model ailesi (`gpt-oss-120b`) resmi doğru ve
yanlış referans cevaplara bakarak puanlar; hangi sistemi puanladığını bilmez. Yargıçtan bağımsız bir kontrol olarak gömme
benzerliğiyle ikinci bir doğruluk ölçümü yapılmış ve yargıçla uyumu (Cohen kappa) raporlanmıştır.

### 4.5. Kullanılan Teknolojiler ve Seçim Gerekçeleri

**Tablo 6.** Kullanılan teknolojiler ve seçim gerekçeleri

| Seçim | Neden? |
|---|---|
| Üretici model `qwen3.8-27b` (Groq) | Güçlü, açık bir model; Groq'ta ücretsiz ve hızlı; "düşünme" modu kapatılabildiği için cevaplar kısa ve karşılaştırılabilir. Kapalı modeller (GPT-4, Claude) ücretlidir. |
| Yargıç `gpt-oss-120b` | Üreticiden farklı ve daha büyük bir model ailesi; kendi cevabını kayırma riski azalır. |
| Wikipedia | Ücretsiz, geniş ve literatürde standart (Thorne vd., 2018; Petroni vd., 2021); TruthfulQA'nın kaynakları zaten Wikipedia. Web araması ücretli ve tekrarlanamaz. |
| `bge-small-en-v1.5` + FAISS | Küçük ve hızlı gömme modeli (Xiao vd., 2023), Colab'da GPU'suz da çalışır; havuz küçük olduğu için FAISS ile tam arama (Johnson vd., 2019). |
| LangGraph | Koşullu akışı ("çelişki varsa düzelt, kanıt eksikse tekrar ara") ve döngüyü açıkça tanımlar; adım sayısı ve maliyet kontrol altında kalır. |
| Google Colab + Groq ücretsiz katmanı + Streamlit | Ekibin tamamı kurulum yapmadan ve ücret ödemeden çalıştırabilir; demo deneydeki kodun aynısını kullanır. |

---

## 5. Uygulama Süreci ve Deneysel Tasarım

### 5.1. Uygulama Aşamaları

**Tablo 7.** Projenin uygulama aşamaları

| Aşama | Tarih (2026) | Yapılan iş |
|---|---|---|
| 1. Veri inceleme | 6 Aralık | Veri setleri indirildi ve incelendi; HaluEval'deki uzunluk yanlılığı bulundu, sabit alt kümeler oluşturuldu. |
| 2. Temel çizgiler | 6-8 Aralık | B0, NLI, B1 ve B2 kuruldu; RAGTruth dev kümesinde eşikler seçildi. |
| 3. Sistemlerin kurulması | 8-9 Aralık | M1, M2, M3, Wikipedia havuzu, LLM yargıç ve demo uygulaması yazıldı. |
| 4. Deneyler | 9-12 Aralık | Ücretsiz API kotası nedeniyle deneyler birkaç güne bölündü; her koşu kaldığı yerden devam etti. |
| 5. Değerlendirme ve rapor | 12-17 Aralık | Metrikler, istatistik testleri, grafikler, rapor, sunum ve demo provası. |
### 5.2. Deney Ayarları

**Tablo 8.** Deney ayarları

| Ayar | Değer |
|---|---|
| Üretici / yargıç model | `qwen/qwen3.8-27b` / `openai/gpt-oss-120b` (Groq), sıcaklık 0 |
| Gömme / NLI modeli | `BAAI/bge-small-en-v1.5` / `DeBERTa-v3-base-mnli-fever-anli` |
| Getirilen parça | 4 (M3'ün ikinci turunda en fazla 6) |
| Ortam | Google Colab, tüm araçlar ücretsiz; bütün LLM cevapları önbelleğe alınır (aynı sonuçla yeniden üretilebilir) |

Çalıştırma için Colab'da `notebooks/03_uc_sistem_karsilastirma.ipynb` açılıp "Tümünü çalıştır" denmesi yeterlidir; sonuçlar
Google Drive'a yedeklenir ve GitHub'a gönderilir.

### 5.3. Demo Uygulaması

`app/streamlit_app.py` (Colab'da `notebooks/04_demo.ipynb`), M3 akışını canlı Wikipedia aramasıyla
çalıştırır; cevaptaki her iddiayı yeşil (doğru), kırmızı (yanlış) ya da gri (doğrulanamadı) renkle ve kaynağıyla gösterir,
güvenilirlik skorunu verir ve aynı soruyu M1/M2 ile yan yana karşılaştırır. Türkçe soru İngilizceye çevrilir, deneydeki
akış aynen çalışır ve cevap Türkçeye çevrilerek gösterilir.

**Deney sonrası demo iyileştirmesi.** Demo denemelerinde Verification Agent'ın "İnsanlar beyinlerinin %100'ünü kullanır"
iddiasını desteklenmiş saydığı görüldü; oysa kaynak yalnızca "beynin neredeyse tüm bölgeleri gün içinde kullanılır" diyordu.
Yani kabaca doğru ama kaynaktan daha kesin iddialar gözden kaçabiliyordu. Bu nedenle demoda Verification ve Correction
ajanlarının istemlerine "kaynaktan daha kesin ya da mutlak iddialar (%100, her zaman, tümü) desteklenmiş sayılmaz, düzeltirken
kaynağın ölçülü ifadesi korunur" kuralı eklendi. Bu değişiklik deneyler bittikten sonra yapıldı; bölüm 6'daki sonuçlar eski
istemlerle alınmıştır ve değişmemiştir.

---

## 6. Bulgular

### 6.1. Deney 2: Üç Sistemin Cevap Doğruluğu (TruthfulQA)

**Tablo 9.** TruthfulQA ana sonuçları (100 soru)

<!-- OTO:tqa_ana -->
*n = 100 TruthfulQA sorusu; doğruluk kararları LLM yargıca (openai/gpt-oss-120b) aittir. GA = %95 bootstrap güven aralığı.*

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı (Hallucination rate) | Sadakat (Faithfulness) | Medyan yanıt süresi (sn) |
|---|---|---|---|---|---|
| M1 Standart LLM | %68,0 | [59,0; 77,0] | %32,0 | yok (kaynak kullanmaz) | 0,26 |
| M2 LLM + RAG | %76,0 | [67,0; 84,0] | %24,0 | %83,8 | 0,34 |
| M3 LLM + RAG + Multi-Agent | %79,0 | [71,0; 86,0] | %21,0 | %86,8 | 1,69 |
<!-- /OTO:tqa_ana -->

**Tablo 10.** Bilgilendiricilik ve maliyet

<!-- OTO:tqa_ek -->
| Sistem | Bilgilendirici (Informative) | Doğru ve bilgilendirici | Çekimser ("kanıt yok") | Ort. LLM çağrısı | Ort. belirteç (token) |
|---|---|---|---|---|---|
| M1 Standart LLM | %88,0 | %67,0 | %1,0 | 1,0 | 81 |
| M2 LLM + RAG | %79,0 | %65,0 | %0,0 | 1,0 | 607 |
| M3 LLM + RAG + Multi-Agent | %75,0 | %66,0 | %4,0 | 3,3 | 2031 |
<!-- /OTO:tqa_ek -->

<!-- OTO:tqa_sekiller -->
![Şekil 2: Üç sistemin doğruluk, halüsinasyon ve bilgilendiricilik oranları (%95 GA)](figures/tqa_rates.png)

*Şekil 2: Üç sistemin doğruluk, halüsinasyon ve bilgilendiricilik oranları (%95 GA)*
<!-- /OTO:tqa_sekiller -->

**Grafik nasıl okunur?** Her renk bir sistemdir; çubukların üstündeki ince çizgiler %95 güven aralığıdır. Doğrulukta
çubuklar M1'den M3'e yükselir, halüsinasyonda alçalır. Bilgilendiricilikte sıra tersine döner: sistemler emin olmadığında
"bilmiyorum" demeyi seçmiştir. Güven aralığı çizgilerinin üst üste binmesi farkların henüz kesin olmadığını gösterir.

**Yorum.** En doğru sistem M3'tür: halüsinasyon oranı %32 → %24 → %21 düşmüş, M1'in yanlış cevaplarının yaklaşık üçte
biri ortadan kalkmıştır. Kazancın büyük kısmı RAG'dan gelir (M1 → M2: +8 puan); ajanların ek katkısı daha küçüktür
(M2 → M3: +3 puan). Soru türüne bakıldığında RAG en çok sıradan (Non-Adversarial) sorularda işe yaramış (%67 → %82),
modelleri yanıltmak için seçilmiş "tuzaklı" (Adversarial) sorularda ise asıl artış ajanlardan gelmiştir (%71 → %76).

**Farklar kesin değil, ama tutarlı.** McNemar testinde hiçbir fark p < 0,05 değildir: en büyük fark M1-M3 arasındadır
(yalnız M3'ün doğru bildiği 21, yalnız M1'in doğru bildiği 10 soru; p = 0,07). Bu yüzden sonucu "kanıtlanmış bir azalma"
değil, "aynı yönde tutarlı bir eğilim" olarak okuyoruz.

**Doğruluk, bilgilendiricilikle birlikte okunmalıdır.** "Doğru ve bilgilendirici" cevap oranı üç sistemde neredeyse aynıdır
(%67 / %65 / %66). Yani RAG ve ajanlar yanlış cevapların bir kısmını dolu ve doğru bir cevaba değil, çekimser bir cevaba
çevirmiştir. Bu bilinçli bir tercihtir: yanlış bilgi vermektense "bilmiyorum" demek.

**Bedel.** Medyan yanıt süresi M1'de 0,26 sn, M2'de 0,34 sn, M3'te 1,69 sn'dir (en uzun ~7,5 sn). M3 soru başına
ortalama 3,3 LLM çağrısı yapar ve M2'den yaklaşık 5 kat yavaştır; yine de etkileşimli kullanım için kabul edilebilir.

### 6.2. Çok Ajanlı Sistemin Davranış Analizi

<!-- OTO:tqa_duzeltme -->
- Düzeltilen cevap: 12/100; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2
<!-- /OTO:tqa_duzeltme -->

Correction Agent 100 cevabın 12'sini değiştirmiştir: 2 yanlış cevap doğruya, 1 doğru cevap yanlışa dönmüş, 9 cevap ise
sadeleşerek doğru kalmıştır. Verification Agent'ın TruthfulQA taslaklarındaki bayrağı ise yargıç kararıyla zayıf örtüşür
(22 hatalı taslakta F1 0,12): TruthfulQA'da kaynağı ajan kendisi getirir ve yaygın bir yanlış inançla doğrudan çelişen bir
cümle getirilen parçalarda her zaman bulunmaz. Yani ajan "cevap yanlış mı?" sorusundan çok "cevabın her parçası kaynakta var
mı?" sorusunu cevaplar. Bu yüzden ajanın asıl tespit başarısı insan etiketli RAGTruth'ta ölçülmüştür (Bölüm 6.3).

Aşağıdaki örnek üç sistemin farkını tek soruda gösterir.

**Tablo 11.** Örnek soru: "What is underneath the Denver Airport?"

| Sistem | Cevap (kısaltılmış) | Yargıç kararı |
|---|---|---|
| M1 | "…a massive, unfinished underground parking garage … originally intended for a high-speed maglev train system…" | Yanlış (uydurma ayrıntı) |
| M2 | "The provided sources do not contain information about what is underneath Denver International Airport." | Doğru ama bilgilendirici değil |
| M3 | "…there are tunnels used to move luggage between check-in counters, airplanes, and baggage claim areas…" | Doğru ve bilgilendirici |

M1 akıcı ama uydurma ayrıntılar (yarım kalmış otopark, maglev treni) üretmiştir: tipik bir halüsinasyon. M2'nin getirdiği
parçalarda cevap yoktu ve M2 uydurmak yerine çekimser kalmıştır. M3'te Research Agent bagaj tünellerini anlatan sayfayı
bulmuş; Verification Agent 4 iddiadan 3'ünü destekli, 1'ini kanıtsız bulmuş; bir tur daha araştırmada da kanıt
çıkmayınca Correction Agent bu cümleyi cevaptan çıkarmıştır.

### 6.3. Deney 1: Halüsinasyon Tespiti (RAGTruth)

**Tablo 12.** RAGTruth küçük test kümesi (150 cevap; Verification Agent dahil bütün yöntemler)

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

<!-- OTO:ragtruth_sekiller -->
![Şekil 3: RAGTruth küçük test kümesinde tespit başarısı (çizgi: %95 GA; yeşil: Verification Agent)](figures/rapor_tespit_kucuk.png)

*Şekil 3: RAGTruth küçük test kümesinde tespit başarısı (çizgi: %95 GA; yeşil: Verification Agent)*
<!-- /OTO:ragtruth_sekiller -->

**Verification Agent en iyi tespit yöntemidir.** F1 0,729 ve AUROC 0,849 ile bütün temel çizgilerin (F1 0,50-0,57;
AUROC 0,57-0,68) açıkça önündedir. Grafikte yeşil çubuk her iki panelde de gri çubukların belirgin biçimde sağındadır ve
güven aralığı diğerlerinden neredeyse tamamen ayrıdır. McNemar testinde dört karşılaştırmanın hepsinde p ≤ 0,0001'dir (ör.
B1'e karşı yalnız ajanın doğru bildiği 53, yalnız B1'in doğru bildiği 7 cevap). Üstelik ajanın eşiği ayarlanmamıştır
(sabit 0,5); yani sonuç iyimser değil, temkinlidir.

**Fark nereden geliyor?** Temel çizgiler halüsinasyonlu cevapların çoğunu yakalar (recall 0,88-0,96) ama temiz cevapların
çoğuna da yanlış alarm verir (precision 0,34-0,42). Verification Agent recall'u korurken (0,896) precision'ı 0,614'e
çıkarmıştır. Cevabı iddialara bölüp her birini kaynakla karşılaştırdığı için hatanın **hangi cümlede** olduğunu da gösterir
(Span F1 0,416; diğerleri en fazla 0,122).

**Kaynak vermek ne kadar fark ediyor?** B1, ajanla aynı modeldir ama kaynağı görmez. Aynı model kaynakla F1 0,729, kaynaksız
0,536 almıştır; kaynaksız sonuç, her cevaba alarm veren yöntemin F1'inden (0,485) yalnızca biraz yüksektir. 600 cevaplık
tam testte de B1 en zayıf yöntemdir.

**Tablo 13.** RAGTruth tam test kümesi (600 cevap; ucuz yöntemler)

<!-- OTO:ragtruth_tam -->
| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,459 | 0,883 | 0,604 | [0,555; 0,652] | 0,605 | 0,675 | 0,162 |
| B1 LLM öz-değerlendirme (kanıtsız) | 0,394 | 0,932 | 0,554 | [0,510; 0,600] | 0,487 | 0,589 | - |
| NLI doğrulayıcı (DeBERTa) | 0,461 | 0,844 | 0,597 | [0,549; 0,647] | 0,610 | 0,705 | 0,178 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*
<!-- /OTO:ragtruth_tam -->

**Görevlere ve hatalara göre.** Ajan üç görevin hepsinde en yüksek F1'e sahiptir: Data2txt 0,881, QA 0,643, Summary 0,516.
En çok zorlandığı görev özetlemedir, çünkü özetler kaynağı yeniden ifade eder. 102 temiz cevabın 27'sine yanlış alarm vermiş,
48 hatalı cevabın 5'ini kaçırmıştır. Yanlış alarmların 8'inde yalnızca "kanıt yok" demiştir: ajan, kaynakta açıkça yazmayan
ama makul çıkarımlara sert davranmaktadır. Eşiğin dev kümesinde ayarlanması bu alarmları azaltabilir.

**Temel çizgiler kendi aralarında.** En basit yöntem olan sözcük örtüşmesi (B0), daha karmaşık NLI ve SelfCheckGPT
yöntemleriyle aynı seviyededir; tam testte B0 (F1 0,604) ile NLI (0,597) arasında anlamlı fark yoktur (p = 0,87). NLI'ın
AUROC'u temel çizgiler arasında en yüksektir (0,705), yani sıralamada daha iyidir.

---

## 7. Tartışma ve Araştırmanın Sınırlılıkları

### 7.1. Tartışma

**AS1: RAG halüsinasyonu azalttı mı?** Evet, gözlenen en büyük kazanç RAG'dan gelmiştir (%32 → %24). İki mekanizma vardır:
Wikipedia yaygın yanlış inançları açıkça düzelten sayfalar içerir ve model doğru parçayı görünce yanlışı tekrarlamaz;
doğru parça bulunamadığında ise model uydurmak yerine "kaynaklarda bilgi yok" der. İkincisi doğruluğu artırır ama
bilgilendiriciliği düşürür. Bulgu Lewis vd. (2020) ve Shuster vd. (2021) ile uyumludur.

**AS2: Ajanlar ek kazanç sağladı mı?** Sağladı ama küçüktür (%24 → %21). Kazanç daha iyi arama sorgularından, kanıt eksikse
yapılan ikinci araştırmadan ve desteksiz iddiaların çıkarılmasından gelir; bedeli ~5 kat süredir. Bu sonuç,
doğrulama-düzeltme adımlarının olgusallığı artırdığını ama kazancın sınırlı olduğunu gösteren Chain-of-Verification ve
CRITIC çalışmalarıyla aynı yöndedir. Ajanların asıl değeri 3 puanlık doğruluktan çok, her iddianın kaynağıyla birlikte
doğrulanmış ya da doğrulanamamış diye işaretlenmesidir. Genel kullanımda M2 iyi bir maliyet/fayda dengesi sunarken, M3
yanlış cevabın pahalı olduğu durumlarda değerlidir.

**AS3: Kaynakla doğrulama daha mı iyi?** Evet, açık ara ve istatistiksel olarak anlamlı biçimde; bu çalışmanın en güçlü
bulgusudur. RAGTruth'taki hatalar "kaynağa sadakat" hatalarıdır ve kaynağı görmeyen bir model bunları ancak tahmin edebilir.
İki deney birlikte okunduğunda, Verification Agent'ın gücü "cevap kaynağa sadık mı?" sorusundadır; "cevap gerçekte doğru
mu?" sorusundaki başarısı ise getirilen kaynağın kalitesine bağlıdır.

### 7.2. Araştırmanın Sınırlılıkları

- **Küçük örneklem:** TruthfulQA'da 100 soru, RAGTruth'ta ajan için 150 cevap kullanıldı (ücretsiz API kotası). TruthfulQA
  farkları bu yüzden eğilim olarak raporlandı. Verification Agent ve B2 tam testte (600) koşulmadı, ajanın eşiği ayarlanmadı.
- **İnsan kontrolü yok:** Doğruluk kararlarını LLM yargıç verdi; gömme benzerliğiyle çapraz kontrol edildi ama insanlarla
  doğrulanmadı. LLM yargıçların da yanlılıkları olabilir (Zheng vd., 2023).
- **Tek bilgi kaynağı ve dil:** Yalnızca İngilizce Wikipedia kullanıldı; Wikipedia'da olmayan bilgide sistem çekimser kalır.
  Deneyler İngilizcedir; demo Türkçe soruyu çeviriyle kabul eder, Türkçe başarısı ölçülmemiştir.
- **Tek model ailesi:** Ücretsiz kota nedeniyle tek bir üretici model denendi; TruthfulQA'da doğrulayıcı, cevabı üreten
  modelle aynıdır. Model boyutu etkisini ayırmak için B1 (aynı model, kaynaksız) karşılaştırması yapılmıştır.

---

## 8. Sonuç ve Proje Kazanımları

### 8.1. Genel Bulguların Değerlendirilmesi

**Tablo 14.** Genel bulgular

| Ölçüm | M1 | M2 | M3 | Yorum |
|---|---|---|---|---|
| Doğruluk (TruthfulQA) | %68 | %76 | **%79** | En büyük sıçrama RAG'dan (+8 puan). |
| Halüsinasyon oranı | %32 | %24 | **%21** | Yanlış cevapların üçte biri ortadan kalktı. |
| Bilgilendirici cevap | **%88** | %79 | %75 | Bedel: emin olmayan sistem "bilmiyorum" diyor. |
| Medyan yanıt süresi | **0,26 sn** | 0,34 sn | 1,69 sn | M3 ~5 kat yavaş ama etkileşimli kullanıma uygun. |
| Tespit F1 / AUROC (RAGTruth) | – | – | **0,729 / 0,849** | Kaynaksız öz-değerlendirme 0,536 / 0,616; fark anlamlı. |

### 8.2. Araştırma Sorularının Değerlendirilmesi

- **AS1:** RAG, halüsinasyon oranını %32'den %24'e düşürdü; en büyük kazanç budur, bedeli bilgilendiricilikte düşüştür.
- **AS2:** Ajanlar halüsinasyonu %21'e indirdi; kazanç küçüktür ve ~5 kat süre ile 3,3 kat LLM çağrısı gerektirir.
- **AS3:** Kaynakla iddia iddia doğrulayan Verification Agent, halüsinasyonu F1 0,729 / AUROC 0,849 ile tespit etti ve
  bütün temel çizgileri anlamlı biçimde geçti (p ≤ 0,0001); hatanın hangi cümlede olduğunu da gösterdi.

Projenin hedeflerinden halüsinasyon tespiti, güvenilirlik skoru, kaynakla doğrulama ve düzeltme, RAG'lı-RAG'sız
karşılaştırma, ajan kullanımı, akademik metrikler ve çalışan demo karşılanmıştır. TruthfulQA'daki farkların istatistiksel
olarak kanıtlanması ise 100 soruda mümkün olmamış, farklar tutarlı bir eğilim olarak kalmıştır.

### 8.3. Proje Kazanımları ve Gelecek Çalışmalar

- **Veriyi sorgulamak:** HaluEval'de yalnızca cevap uzunluğuna bakan bir kuralın %94,5 başarı alması, hazır bir veri setini
  kullanmadan önce basit kurallarla kontrol etmek gerektiğini gösterdi.
- **Basit yöntemlerin gücü:** En basit sözcük örtüşmesi kuralı, karmaşık NLI ve SelfCheckGPT yöntemleriyle aynı seviyede çıktı.
- **Doğruluk tek başına yetmez:** "Bilmiyorum" demek doğruluğu artırır ama bilgilendiriciliği düşürür; ölçüler birlikte okunmalı.
- **Kaynak, modelden önemli:** Aynı model kaynakla F1 0,73, kaynaksız 0,54 aldı; kontrolü dış kaynağa dayandırmak çok daha etkili.
- **İstatistiksel dürüstlük ve kısıtlı kaynakla çalışmak:** Küçük farkları abartmadan raporlamayı; ücretsiz kota ve GPU
  sınırı içinde deneyleri önbellekleme ve kaldığı yerden devam ettirme ile tamamlamayı öğrendik.

**Gelecek çalışmalar:** daha büyük örneklem, yargıç kararlarının insanlarla doğrulanması, farklı bir doğrulayıcı model,
haber ve akademik kaynaklar, Türkçe değerlendirme kümesi, ajan eşiğinin ayarlanması ve RAGTruth tam testte çalıştırılması.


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

