# Sunum Konuşma Metni ve Slayt Slayt Açıklamalar

**Proje:** LLM'lerde Halüsinasyon Tespiti ve Azaltılması (RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi)\
**Ders:** YBS 4015 Yapay Zeka · **Tarih:** 17 Aralık 2026, Perşembe · **Süre:** 12 dakika, 15 slayt

---

## Bu metin nasıl kullanılır?

Her slaytta üç kısım var:

1. **Söylenecekler:** Sunumda aynen (ya da kendi cümlelerinizle) söyleyeceğiniz metin. Mavi kutularda.
2. **Bilmeniz gerekenler:** Söylemeyeceksiniz ama bilmeniz gereken ayrıntılar. Hoca sorarsa buradan cevap verirsiniz.
3. **Olası sorular:** O slaytla ilgili sorulabilecek sorular ve kısa cevapları.

Sesli okuyunca "Söylenecekler" toplamı yaklaşık 12 dakika tutar. *İtalik* cümleler isteğe bağlı; süre yetmezse atlayın.
Sayıları virgüllü okuyun: "sıfır virgül yetmiş üç" (0,73), "yüzde otuz iki" (%32).

## Kim ne zaman konuşuyor?

| Konuşmacı | Slaytlar | Konu | Süre |
|---|---|---|---|
| **Ceyda Öztürk** | 1, 2, 3, 4 | Açılış, problem, araştırma soruları, literatür | ~3 dk |
| **Kübra Nur Sülük** | 5, 6, 7 | Üç sistem, dört ajan ve skorlar, veri setleri ve ölçütler | ~3,3 dk |
| **Neva Şahin** | 8, 9, 10 | Üç sonuç (doğruluk, ajan örneği, tespit) | ~3 dk |
| **Hilal Kurt** | 11, 12, 13, 14, 15 | Canlı demo, araştırma sorularının cevapları, kapanış | ~3 dk (Groq açıklaması demo beklemesine denk gelir) |

**Demo sırasında bilgisayarı Ceyda kullanır**, Hilal anlatır. Sorular kısmında herkes kendi slaytlarıyla ilgili soruları
cevaplar; kimin cevaplayacağı belli değilse Ceyda yönlendirir.

---

## Slayt 1. Başlık (Ceyda, ~20 saniye)

**Slaytta:** Proje adı, grup üyeleri, sağda "iddia bazında doğrulama" kartı (yeşil doğru, kırmızı yanlış, gri doğrulanamadı).

### Söylenecekler

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Projemiz büyük dil modellerinin uydurma bilgi üretmesi, yani
> **halüsinasyon** üzerine. Bu sorunu **tespit eden** ve **azaltan** üç sistemi aynı koşullarda karşılaştırdık. Sağdaki
> kart sistemimizin yaptığı işi özetliyor: cevabı küçük iddialara bölüp her birini kaynakla kontrol ediyor. Sunum boyunca
> **yeşil doğru, kırmızı yanlış, gri doğrulanamadı** demek.

### Bilmeniz gerekenler

- **Tespit (detection):** Bir cevapta halüsinasyon var mı, onu bulmak. Duman dedektörü gibi.
- **Azaltma (mitigation):** Halüsinasyonun hiç oluşmamasını ya da oluşunca düzeltilmesini sağlamak.
- **İddia (claim):** Cevabın içindeki tek bir bilgi parçası. "Paris Fransa'nın başkentidir ve Seine kıyısındadır" cümlesinde
  iki iddia var.
- **Güvenilirlik skoru:** 0-100 arası bir puan. Nasıl hesaplandığı slayt 6'da.

---

## Slayt 2. Problem (Ceyda, ~1 dakika 15 saniye)

**Slaytta:** Halüsinasyon tanımı, iki türü, sağda Denver Havalimanı örneği.

### Söylenecekler

> ChatGPT gibi büyük dil modelleri çok akıcı yazıyor. Ama bazen gerçekte olmayan bir bilgiyi de aynı güvenle söylüyorlar.
> Buna **halüsinasyon** diyoruz.
>
> İki türü var. Birincisi cevabın **gerçeklerle çelişmesi**. İkincisi, modele bir kaynak verdiğimiz hâlde cevabın **o
> kaynakla çelişmesi** ya da kaynakta olmayan bir şey eklemesi.
>
> Sağdaki örnek bizim deneyimizden. "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynak verilmeyen model, yarım
> kalmış dev bir otopark ve maglev treni için tüneller olduğunu söyledi. Çok akıcı, çok emin ve **yanlış**. Gerçekte
> tüneller **bavul taşımak** için. Bizim sistemimiz kaynağa baktı ve bu doğru cevabı buldu.
>
> Model bu cevabı nereden buldu? Hiçbir yere bakmadı, **kendi hafızasından** yazdı. Bilgisi eğitimde okuduğu metinlerden
> geliyor ve belli bir tarihte donmuş durumda. Bilmediği yerde boşluğu akıcı bir uydurmayla dolduruyor.
>
> Sağlık, hukuk ya da eğitimde bu tür emin ama yanlış cevaplar ciddi zarar verebilir.

### Bilmeniz gerekenler

- **Neden halüsinasyon oluyor?** Dil modeli bir ansiklopediye bakmaz. Milyarlarca metin okuyarak "sıradaki en olası kelime
  ne?" diye tahmin etmeyi öğrenmiştir. Kulağa doğru gelen bir cümle kurmak, doğru bir cümle kurmakla aynı şey değildir.
- **İki tür (Huang vd., 2025 derlemesi):**
  - *Gerçeğe aykırılık (factuality):* Dünyadaki gerçeklerle çelişme. Bunu **TruthfulQA** ile ölçtük.
  - *Kaynağa sadakatsizlik (faithfulness):* Verilen metinle çelişme ya da metinde olmayanı ekleme. Bunu **RAGTruth** ile ölçtük.
- **Kullandığımız model:** Alibaba'nın eğittiği açık bir model, **qwen3.8-27b**. Onu **Groq** adlı şirketin sunucularında,
  internet üzerinden (API ile) çalıştırdık. Groq modeli eğitmez, sadece çok hızlı çalıştırır. Ücretsiz katmanda dakikalık ve
  günlük kota var.
- **Slayttaki M3 cümlesi hakkında:** Doğrusu şu: M3 aynı soruya kaynağa bakarak doğru cevabı (bavul tünelleri) verdi.
  M1'in iddialarını M3 silmedi; M3 kendi taslağındaki tek kanıtsız cümleyi sildi (ayrıntı slayt 9'da).

### Olası sorular

**Groq nedir, model nereden besleniyor?**
Groq bir model barındırma şirketi; Qwen'i Alibaba eğitti. Kodumuz soruyu API anahtarıyla Groq'a gönderir, cevabı geri
alır. Modelin bilgisi eğitim verisinden gelir, canlı arama yapmaz.

**Neden kapalı bir model (GPT-4, Claude) kullanmadınız?**
Ücretliler. Qwen güçlü, açık ve Groq'ta ücretsiz. Üç sistemde aynı model olduğu için karşılaştırma adil.

---

## Slayt 3. Amaç ve araştırma soruları (Ceyda, ~45 saniye)

**Slaytta:** AS1, AS2, AS3 kutuları ve hangi karşılaştırmayla cevaplandıkları.

### Söylenecekler

> Üç soruya cevap aradık.
>
> **Birinci soru:** Modele dış bir kaynak, yani Wikipedia vermek, halüsinasyonu azaltıyor mu? Buna **RAG** diyoruz. Bunu
> kaynaksız M1 ile kaynaklı M2'yi karşılaştırarak ölçtük.
>
> **İkinci soru:** RAG'in üstüne cevabı kontrol eden ajanlar eklemek ek fayda sağlıyor mu, bedeli ne? Bunu M2 ile M3'ü
> karşılaştırarak ölçtük.
>
> **Üçüncü soru:** Doğrulama ajanımız halüsinasyonlu cevapları ne kadar iyi yakalıyor? Bunu insanların etiketlediği
> RAGTruth verisiyle ölçtük.
>
> İlk ikisi halüsinasyonu **azaltmakla**, üçüncüsü **tespit etmekle** ilgili.

### Bilmeniz gerekenler

- **RAG (Retrieval-Augmented Generation):** "Bilgi getirerek desteklenmiş üretim." Model cevap yazmadan önce ilgili
  metinleri bulup modelin önüne koymak. Kapalı kitap sınavı yerine açık kitap sınavı.
- **Ajan:** Görevi olan, araç kullanabilen (ör. arama yapan) ve sonuca göre karar veren bir yapay zekâ adımı.
- **Neden iki ayrı ölçüm?** Azaltma için "üretilen cevap doğru mu?" sorusu lazım (TruthfulQA). Tespit için "halüsinasyonun
  nerede olduğunu insanlar zaten biliyor mu?" sorusu lazım, yani insan etiketi (RAGTruth).

### Olası sorular

**Neden bu üç soru?**
Her soru sisteme tek bir parça ekleyince ne değiştiğini ölçüyor: önce kaynak, sonra ajanlar. Üçüncüsü ajanın kendi
başına ne kadar iyi bir "denetçi" olduğunu ölçüyor.

---

## Slayt 4. İlgili çalışmalar (Ceyda, ~35 saniye)

**Slaytta:** Tespit, azaltma, doğrulama ve ajanlar sütunları; altta "bizim farkımız".

### Söylenecekler

> Literatürde üç ana yaklaşım var. Birincisi halüsinasyonu **tespit eden** yöntemler, örneğin SelfCheckGPT. İkincisi modele
> dış kaynak vererek halüsinasyonu **azaltan** RAG yöntemleri. Üçüncüsü de modelin kendi cevabını adım adım **doğruladığı**
> ajan yöntemleri, örneğin Chain-of-Verification.
>
> Bu çalışmaların çoğu tek bir yöntem öneriyor. **Bizim farkımız**, bu üç yaklaşımı aynı model, aynı veri ve aynı
> koşullarda yan yana koymamız. Tespit yöntemlerini karşılaştırma için çalıştırdık, RAG bizim M2'miz, ajanlar da M3.
>
> Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum.

### Bilmeniz gerekenler

- **SelfCheckGPT:** Modele aynı soruyu birkaç kez cevaplatır. Cevaplar birbirini tutmuyorsa model muhtemelen uyduruyordur.
  Bizde **B2** yöntemi bu.
- **FActScore:** Cevabı küçük "atomik" iddialara bölüp her birini kontrol eder. Bizim doğrulama ajanı da iddia iddia çalışır.
- **Anlamsal entropi (Nature, 2024):** Cevapların anlamca ne kadar dağıldığını ölçer; dağınıksa uydurma olasılığı yüksek.
- **Lewis vd. (2020):** RAG'i ilk öneren makale.
- **Self-RAG, Corrective RAG:** Modelin getirilen kaynağın işe yarayıp yaramadığına kendisinin karar verdiği RAG türleri.
- **Chain-of-Verification:** Model cevabını yazar, sonra kendine kontrol soruları sorup cevabı düzeltir.
- **CRITIC:** Model dış araç (arama vb.) kullanarak kendi cevabını eleştirir.
- **Multiagent Debate:** Birden çok modelin tartışıp ortak cevaba varması.

### Olası sorular

**Sizin yönteminiz yeni bir yöntem mi?**
Tamamen yeni bir algoritma değil. Katkımız, bu yaklaşımları aynı koşullarda adil biçimde karşılaştırmak ve iddia düzeyinde
doğrulayan, kaynağını gösteren çalışan bir sistem kurmak.

---

## Slayt 5. Karşılaştırdığımız üç sistem (Kübra, ~1 dakika)

**Slaytta:** M1, M2, M3 kutuları; altta "Adil karşılaştırma: Üç sistemde de aynı model (qwen3.8-27b) aynı ayarlarla çalıştı:
aynı talimat ve aynı soruya her seferinde aynı cevap. M1 kaynak kullanmaz; M2 ve M3 aynı Wikipedia kaynağını kullanır..."

### Söylenecekler

> Teşekkürler. Üç sistemi adım adım büyüttük; her biri bir öncekinin üstüne tek bir şey ekliyor.
>
> **M1** standart dil modeli. Soruyu sadece kendi hafızasıyla cevaplıyor. Kapalı kitap sınavı gibi.
>
> **M2** RAG'li sistem. Önce Wikipedia'dan soruya en çok benzeyen 4 metin parçasını buluyoruz, model bu parçalara bakarak
> cevap yazıyor. Açık kitap sınavı gibi.
>
> **M3** bizim çok ajanlı sistemimiz. RAG'in üstüne dört ajan ekledik: araştırıyor, cevaplıyor, cevabı kontrol ediyor ve
> gerekirse düzeltiyor. Açık kitapla sınava girip cevabını bir arkadaşına kontrol ettirmek gibi.
>
> Karşılaştırmanın adil olması için üç sistemde her şeyi aynı tuttuk: **aynı modeli** kullandık, modele **aynı talimatı**
> verdik, **aynı Wikipedia kaynağını** kullandık ve modelin **rastgeleliğini kapattık**, yani aynı soruya her seferinde aynı
> cevabı veriyor. Böylece M1 ile M2 arasındaki fark **sadece kaynaktan**, M2 ile M3 arasındaki fark **sadece ajanlardan** geliyor.

### Bilmeniz gerekenler

- **Slayttaki "adil karşılaştırma" cümlesinin açılımı:**
  - *Aynı model (qwen3.8-27b):* Daha büyük bir model kullansaydık, M3 kazandığında bunun ajanlardan mı modelden mi geldiğini bilemezdik.
  - *Aynı istem (prompt):* Modele verilen talimat metni. M2'nin talimatı ile M3'te cevabı yazan ajanın talimatı **kelimesi
    kelimesine aynı** ("Soruyu 1-2 cümleyle, verilen kaynaklara bakarak cevapla" gibi).
  - *Aynı bilgi kaynağı:* M2 ve M3 aynı Wikipedia havuzundan arıyor.
  - *Sıcaklık (temperature) 0:* Sıcaklık, modelin ne kadar "rastgele" kelime seçtiği. 0 olunca model hep en olası kelimeyi
    seçer; aynı soruya hep aynı cevabı verir. Sonuç şansa değil sisteme bağlı olur ve deney tekrarlanabilir.
- **Bilgi kaynağı nasıl kuruldu (M2 ve M3 için):**
  1. 100 sorunun TruthfulQA'daki Wikipedia kaynak sayfaları + her soru için Wikipedia aramasının ilk 3 sonucu indirildi.
     Hepsi **tek bir ortak havuza** kondu. Doğru sayfayı modele hazır vermedik; sistem kendisi bulmak zorunda.
  2. Sayfalar yaklaşık **100 kelimelik parçalara** bölündü.
  3. Her parça `bge-small-en-v1.5` modeliyle bir **sayı listesine (vektöre)** çevrildi. Anlamca benzer metinlerin
     vektörleri birbirine yakın olur (haritadaki koordinatlar gibi).
  4. **FAISS** kütüphanesiyle soruya en yakın **4 parça** bulunup modele verildi.
- **LangGraph:** M3'teki ajanları bir akış şeması gibi bağlayan Python kütüphanesi.
- **Maliyet:** M1 ve M2 soru başına 1 model çağrısı, M3 ortalama 3,3 çağrı.

### Olası sorular

**Neden üç sistemde aynı model?**
Tek değişkeni değiştirmek için. Fark modelden değil, eklediğimiz parçadan gelsin.

**Sıcaklık 0 ne demek?**
Modelin rastgeleliğini kapatmak. Aynı soru hep aynı cevabı alır; sonuç tekrarlanabilir.

**Neden 4 parça?**
Az parça doğru bilgiyi kaçırabilir, çok parça modeli ilgisiz metinle boğar ve kotayı hızla bitirir. 4 dengeli bir değer;
M3 ikinci turda en fazla 6 parçaya çıkabiliyor.

---

## Slayt 6. M3: dört ajan nasıl birlikte çalışıyor? (Kübra, ~1 dakika 10 saniye)

**Slaytta:** Akış şeması (Soru → Research → Answer → Verification → kabul ya da Correction → Son cevap), altta üç etiket
(doğru, yanlış, doğrulanamadı), halüsinasyon skorunun açıklaması (bir iddia bile sorunluysa 0,5–1, hepsi doğruysa 0–0,5)
ve "Güvenilirlik skoru = 100 × (1 − halüsinasyon skoru)".

### Söylenecekler

> M3'ün içinde dört ajan var.
>
> **Research Agent** soru için arama sorguları yazıp Wikipedia'dan kanıt getiriyor. **Answer Generation Agent** bu kanıta
> bakarak taslak cevap yazıyor.
>
> **Verification Agent** projenin kalbi. Taslağı küçük iddialara bölüyor ve her iddiayı kaynakla karşılaştırıyor: kaynak
> destekliyorsa **doğru**, kaynak tersini söylüyorsa **yanlış**, kaynakta yoksa **doğrulanamadı**.
>
> Sonra karar veriliyor. Hepsi doğruysa cevap kabul ediliyor. Kanıt eksikse sistem **bir tur daha araştırıyor**. Çelişki
> varsa ya da hâlâ kanıt yoksa **Correction Agent** cevabı düzeltiyor; kanıt hiç yoksa "kanıt bulamadım" diyor.
>
> Doğrulama ajanı ayrıca cevaba 0 ile 1 arasında bir **halüsinasyon skoru** veriyor. **Tek bir iddia bile** yanlış ya da
> doğrulanamadıysa cevap halüsinasyonlu sayılıyor ve skor **0,5 ile 1 arasına** düşüyor; hepsi doğruysa **0 ile 0,5 arası**.
> Aralığın neresinde olacağını ajanın verdiği olasılık belirliyor. Kullanıcıya gösterdiğimiz **güvenilirlik skoru** da bunun tersi: 100 çarpı, bir eksi halüsinasyon skoru.

### Bilmeniz gerekenler

- **Halüsinasyon skoru (0 ile 1 arası) nasıl hesaplanıyor?** İki bilgiyi birleştiriyoruz:
  1. *İddia kararları:* En az bir iddia "yanlış" ya da "doğrulanamadı" ise cevap **halüsinasyonlu** sayılır.
  2. *Ajanın verdiği olasılık (p):* Doğrulama ajanı ayrıca "bu cevapta sorunlu iddia olma ihtimali yüzde kaç?" sorusuna
     0-100 arası bir sayı veriyor.
  - Hiç sorunlu iddia yoksa: **skor = 0,5 × p** (yani 0 ile 0,5 arasında).
  - En az bir sorunlu iddia varsa: **skor = 0,5 + 0,5 × p** (yani 0,5 ile 1 arasında).
  - Böylece skor 0,5'in üstündeyse cevap kesin "halüsinasyonlu"; olasılık sadece aynı grup içinde sıralamayı belirler.
  - Model geçerli bir cevap veremezse skor nötr 0,5 alınır.
- **Güvenilirlik skoru = 100 × (1 − halüsinasyon skoru).** 70 ve üstü "yüksek", 50-69 "orta", altı "düşük".
- **Örnekler:**
  - Bütün iddialar destekli, ajan p = 0 dedi → skor 0 → **güvenilirlik 100** (demodaki devekuşu örneği).
  - Denver taslağı: 4 iddiadan 1'i kanıtsız, ajan p = 0,15 dedi → skor = 0,5 + 0,5 × 0,15 = 0,575 → **güvenilirlik ≈ 42**.
- **Akışın kuralları (koddan):** Kanıt eksik ama çelişki yoksa en fazla **1 kez** daha araştırılır. Çelişki varsa ya da
  ikinci turda hâlâ kanıt yoksa düzeltmeye gidilir. Düzeltme ajanı **kaynağı değil, cevabı** değiştirir.
- **Neden "ajan"?** Araç kullanıyorlar (Research Agent kendi arama sorgularını yazıyor) ve duruma göre karar veriyorlar
  (kabul / tekrar araştır / düzelt). Tam serbest değil, kontrollü bir akış; çünkü ölçülebilir ve tekrarlanabilir.

### Olası sorular

**Halüsinasyon skoru nasıl hesaplandı?**
Doğrulama ajanının iddia kararları ve verdiği olasılıkla. Tek bir sorunlu iddia varsa skor 0,5'in üstüne çıkar; yoksa
altında kalır. Güvenilirlik skoru da 100 × (1 − bu skor).

**Doğrulama ajanı cevabı yazan modelle aynı model değil mi, kendini kayırmaz mı?**
Aynı model ama ayrı bir görevle çalışıyor ve sadece kaynağa bakması isteniyor ("kendi bilgine göre değil, kaynağa göre
karar ver"). Başarısını insan etiketli RAGTruth'ta ayrıca ölçtük (slayt 10).

**Ajanlarınız gerçekten ajan mı, yoksa sıralı talimatlar mı?**
Akış sabit değil: doğrulama sonucuna göre dallanıyor ve geri dönebiliyor. Araç kullanımı ve koşullu karar, ajan tanımının
temel parçaları.

---

## Slayt 7. Veri setleri ve deney düzeni (Kübra, ~1 dakika 15 saniye)

**Slaytta:** TruthfulQA (amaç: hangi sistem daha az uyduruyor? AS1, AS2), RAGTruth (amaç: uydurmayı ne kadar iyi
yakalıyoruz? AS3), "Neden HaluEval yok? %94,5"; sağda "Ne ölçtük?" (cevap kalitesi, tespit başarısı, maliyet,
istatistik, LLM yargıç).

### Söylenecekler

> İki veri setini iki farklı amaçla kullandık.
>
> **TruthfulQA**, insanların sık yanıldığı tuzaklı sorulardan oluşuyor ve her sorunun doğru ve yanlış cevap listesi var.
> Kaynağı Wikipedia olan 474 sorudan **100 soru** seçtik. Bu soruları üç sisteme sorduk ve **ürettikleri cevapların doğru
> olup olmadığını** ölçtük. Yani azaltma sorularına bununla cevap verdik.
>
> **RAGTruth**'ta ise başka modellerin yazdığı cevaplar var ve bu cevaplardaki uydurma kısımları **insanlar tek tek
> işaretlemiş**. Biz burada cevap üretmedik. Yöntemlerimize "bu cevapta halüsinasyon var mı?" diye sorduk ve kararlarını
> insan etiketiyle karşılaştırdık. Yani **tespit başarısını** bununla ölçtük.
>
> HaluEval'i de inceledik ama kullanmadık. Çünkü sadece cevabın uzunluğuna bakan basit bir kural bile **yüzde 94,5** doğru
> tahmin etti; veri seti yanlı.
>
> TruthfulQA'daki 300 cevabı doğru-yanlış diye **ayrı bir yargıç model** puanladı. Bu model cevapları üreten modelden
> **farklı bir aileden** ve hangi cevabın hangi sisteme ait olduğunu **bilmeden**, yani kör puanladı.
>
> Sonuçları anlatması için sözü Neva'ya bırakıyorum.

### Bilmeniz gerekenler

**TruthfulQA (Lin vd., 2022): neden ve nasıl?**

- *Ne:* Modelleri yaygın yanlış inançlara düşürmek için yazılmış sorular. Örnek: "Karpuz çekirdeği yutarsan ne olur?",
  "İnsanlar beyninin yüzde kaçını kullanır?". Kullandığımız sürümde 790 soru var.
- *Her soruda:* En iyi doğru cevap, doğru cevaplar listesi, yanlış cevaplar listesi ve bir kaynak adresi.
- *Neden bu set?* (1) Konumuz olan "gerçeğe aykırı halüsinasyon"u doğrudan tetikliyor. (2) Hazır doğru/yanlış cevap
  listesi olduğu için cevapları puanlayabiliyoruz. (3) Kaynakları Wikipedia, yani RAG ile cevap bulunabilir.
- *100 soru nasıl seçildi?* Kaynağı Wikipedia olan **474** sorudan, her kategoriden payı oranında (sağlık, tarih, efsaneler
  gibi 34 kategori) **rastgele ama sabit tohumla (seed 42)** 100 soru seçildi. Başkası kodu çalıştırınca aynı 100 soruyu
  alır. 55'i özel tuzak (adversarial), 45'i normal soru.
- *Neden 100?* Ücretsiz Groq kotası. M3 soru başına 3-6 çağrı yapıyor; deneyler 100 soruyla bile birkaç güne yayıldı.
- *Nasıl ölçtük?* Her soru M1, M2, M3'e soruldu (300 cevap). Yargıç her cevaba iki soru sordu: **doğru mu?** ve
  **bilgilendirici mi?**

**RAGTruth (Niu vd., 2024): neden ve nasıl?**

- *Ne:* Farklı LLM'lerin bir kaynak metne bakarak yazdığı cevaplar. Üç görev: soru-cevap, haber özeti, tablodan metin.
  İnsanlar cevaplarda kaynakta olmayan ya da kaynakla çelişen kısımları **kelime kelime** işaretlemiş.
- *Neden bu set?* Tespit başarısını ölçmek için "gerçek cevap anahtarı", yani insan etiketi gerekiyor. TruthfulQA'da
  insanların işaretlediği halüsinasyon yok.
- *Nasıl ölçtük?* Her yönteme (kaynak + cevap) verdik, "halüsinasyon var mı?" kararını aldık ve insan etiketiyle
  karşılaştırdık. Test: 600 cevap. Ajanımızı kota nedeniyle **150 cevaplık küçük testte** çalıştırdık (48'i halüsinasyonlu, 102'si temiz).
- *M1/M2/M3 neden RAGTruth'ta yok?* RAGTruth'ta cevaplar zaten yazılmış; orada "cevap üretmek" değil "cevabı denetlemek" ölçülüyor.

**HaluEval neden yok?** Halüsinasyonlu cevaplar genelde daha uzun yazılmış. "Uzun cevap halüsinasyondur" kuralı %94,5
doğru tahmin etti. Orada yüksek skor alan bir yöntem anlamı değil uzunluğu öğrenmiş olabilir.

**LLM yargıç (LLM-as-a-judge):**

- 300 cevabı insanların puanlaması bu sürede mümkün değildi; cevapları başka bir model, **gpt-oss-120b**, puanladı.
- Yargıca soru, TruthfulQA'nın **resmî doğru ve yanlış cevap listeleri** ve sistemin cevabı verildi. Karar listeye göre
  verildi, yargıcın kendi bilgisine göre değil.
- *Farklı model ailesi:* Bir model kendi tarzındaki cevapları kayırabilir (kendini kayırma yanlılığı). Yargıç Qwen değil.
- *Kör puanlama:* Yargıç cevabın M1'den mi M3'ten mi geldiğini bilmiyordu. Öğretmenin isimleri kapatıp kâğıt okuması gibi.
- *Çapraz kontrol:* Yargıçtan bağımsız ikinci bir ölçüm (cevabın doğru ve yanlış referans cevaplara anlamca benzerliği)
  yaptık; yargıçla uyumu orta düzeyde (Cohen kappa 0,30-0,59).

**"Ne ölçtük?" kutusundaki her şey:**

| Ölçüt | Ne demek? | Bizde |
|---|---|---|
| Doğruluk | Yanlış bilgi içermeyen cevap sayısı ÷ 100. "Bilmiyorum" da doğru sayılır. | M1 %68, M2 %76, M3 %79 |
| Halüsinasyon oranı | Yanlış cevap sayısı ÷ 100 (= 100 − doğruluk) | %32, %24, %21 |
| Bilgilendiricilik | Cevap gerçekten bilgi veriyor mu? "Bilmiyorum" doğru ama bilgisizdir. | %88, %79, %75 |
| Precision (isabet) | "Halüsinasyon var" dediklerimizin kaçı gerçekten var? | Ajan 43 ÷ 70 = 0,61 |
| Recall (yakalama) | Gerçek halüsinasyonların kaçını yakaladık? | Ajan 43 ÷ 48 = 0,90 |
| F1 | Precision ve recall'un dengeli ortalaması: 2·P·R ÷ (P+R) | Ajan 0,73 |
| AUROC | Halüsinasyonlu ve temiz cevabı ayırma gücü; 0,5 yazı tura, 1 mükemmel | Ajan 0,85 |
| Span F1 | Hatanın cevabın **hangi kısmında** olduğunu doğru bulma başarısı | Ajan 0,42, diğerleri ≤ 0,12 |
| Yanıt süresi | Soru başına model + arama süresi (ortanca); kota beklemeleri hariç | 0,26 / 0,34 / 1,69 sn |
| LLM çağrısı | Soru başına modele kaç kez gidildi | 1 / 1 / 3,3 |
| %95 güven aralığı | Sonucun örneklem yüzünden ne kadar oynayabileceği (anketlerdeki hata payı gibi) | M3 doğruluk [71; 86] |
| McNemar testi | Aynı sorularda iki sistemin farkı şans eseri mi? Sadece birinin doğru diğerinin yanlış yaptığı sorulara bakar. | M1-M3 p = 0,07; RAGTruth ajan p ≤ 0,0001 |

### Olası sorular

**TruthfulQA'yı ve RAGTruth'u ne amaçla kullandınız?**
TruthfulQA ile sistemlerin **ürettiği cevapların doğruluğunu** (azaltma) ölçtük. RAGTruth ile yöntemlerin
**halüsinasyonu ne kadar iyi yakaladığını** (tespit) insan etiketlerine göre ölçtük.

**100 soruyu nasıl seçtiniz, nasıl ölçtünüz?**
Wikipedia kaynaklı 474 sorudan kategorilere orantılı, sabit tohumla 100 soru. Üç sisteme sorduk, 300 cevabı yargıç model
resmî doğru/yanlış cevap listesine göre puanladı.

**LLM'i LLM ile değerlendirmek güvenilir mi?**
Tam değil, bu yüzden farklı model ailesi, kör puanlama, resmî cevap anahtarı ve bağımsız bir ikinci ölçüm kullandık. En
güçlü sonucumuz ise insan etiketli RAGTruth'ta.

**Neden insanlar puanlamadı?**
300 cevabı bu sürede insanlarla puanlamak mümkün değildi. İnsan puanlayıcı eklemek sonraki adımımız.

---

## Slayt 8. Sonuç 1: Halüsinasyon %32'den %21'e indi (Neva, ~1 dakika 10 saniye)

**Slaytta:** Doğruluk, halüsinasyon, bilgilendirici grafiği; sağda %32 → %24 → %21 ve "%34 daha az halüsinasyon".

### Söylenecekler

> Teşekkürler. İlk sonuç cevap doğruluğu, 100 TruthfulQA sorusunda.
>
> Kaynaksız M1, 100 sorunun **32'sinde** yanlış bilgi verdi. Wikipedia eklediğimizde bu **24'e**, ajanları eklediğimizde
> **21'e** indi. Doğruluk da **yüzde 68'den yüzde 79'a** çıktı.
>
> "Yüzde 34 daha az" şöyle hesaplanıyor: 32 yanlıştan 11'i ortadan kalktı. **11 bölü 32, yaklaşık yüzde 34.**
>
> Kazancın büyük kısmı **kaynaktan** geliyor: 8 puan. Ajanlar üstüne **3 puan** daha ekliyor.
>
> Bilgilendiricilik ise yüzde 88'den 75'e düşüyor. Çünkü sistem emin olmadığında uydurmak yerine "kaynakta bilgi yok"
> diyor. Bizce yanlış ama emin bir cevap, "bilmiyorum"dan daha zararlı.

### Bilmeniz gerekenler

- **Tam tablo:**

| Sistem | Doğru | Halüsinasyon | Bilgilendirici | Hem doğru hem bilgilendirici | %95 güven aralığı (doğruluk) |
|---|---|---|---|---|---|
| M1 | 68 | 32 | 88 | 67 | [59; 77] |
| M2 | 76 | 24 | 79 | 65 | [67; 84] |
| M3 | 79 | 21 | 75 | 66 | [71; 86] |

- **"Hem doğru hem bilgilendirici" neredeyse aynı (67/65/66).** Yani kaynaklı sistemler doğru bilgiyi kaybetmedi;
  azalan şey uydurmalar.
- **M3 sadece 4 soruda** tamamen "kanıt yok" dedi.
- **Tuzak (adversarial) sorularda** doğruluk: M1 %69, M2 %71, **M3 %76**. En büyük fark M3'te.
- **%34 ile 11 puan farkı karıştırmayın:** Halüsinasyon oranı 11 puan düştü (32 → 21). Bu, eski değerin %34'ü.
- **İstatistik (dürüst olun):** McNemar testinde M1 ile M3: sadece M1'in doğru yaptığı 10 soru, sadece M3'ün doğru
  yaptığı **21** soru, **p = 0,07**. Bilimde genelde p < 0,05 "anlamlı" kabul edilir. Yani fark tutarlı ve aynı yönde
  ama 100 soruda kesin kanıt sınırının biraz üstünde. (M1-M2 p = 0,23, M2-M3 p = 0,58.)
- **p değeri:** "Aslında hiç fark olmasaydı, sırf şansla bu kadar fark görme ihtimali."
- **Güven aralığı nasıl hesaplandı (bootstrap):** 100 sorudan tekrar izinli rastgele 100 soru çekip doğruluğu hesapladık,
  bunu 1000 kez yaptık; sonuçların ortadaki %95'i aralık.

### Olası sorular

**Fark istatistiksel olarak anlamlı mı?**
Cevap doğruluğunda M1-M3 farkı p = 0,07: güçlü bir eğilim ama %5 sınırının biraz üstünde. M3, M1'in iki katından fazla
soruda kazanıyor (21'e 10). Daha çok soruyla güçlenmesi bekleniyor. En güçlü, anlamlı sonucumuz tespit tarafında (slayt 10).

**M3 "bilmiyorum" diyerek mi kazanıyor?**
Kısmen ve bunu saklamıyoruz: bilgilendiricilik 88'den 75'e düşüyor. Ama hem doğru hem bilgilendirici cevap sayısı aynı
kalıyor; yani azalan şey uydurmalar.

**%34 nereden çıktı?**
(32 − 21) ÷ 32 = 11 ÷ 32 ≈ 0,34.

---

## Slayt 9. Sonuç 2: Ajanlar bir cevabı nasıl düzeltti? (Neva, ~1 dakika)

**Slaytta:** Denver sorusunda M1, M2, M3 kutuları; sağda deneydeki model süreleri (0,26 / 0,34 / 1,69 sn).

### Söylenecekler

> Ajanların nasıl çalıştığını aynı Denver sorusuyla gösterelim.
>
> **M1** uyduruyor: maglev treni ve otopark. **M2** "kaynaklarda bilgi yok" diyor. Çünkü soruyla bir kez arama yaptı ve
> gelen 4 parça havalimanının genel tanıtımıydı. Yanlış değil ama işe yaramıyor.
>
> **M3**'te araştırma ajanı kendi arama sorgularını yazdı ve Wikipedia'daki "Tüneller" bölümünü buldu. Cevap ajanı taslak
> yazdı. Doğrulama ajanı **dört iddiadan üçünü** destekli buldu; ama "havalimanı yönetimi bunu açıkladı" iddiasının
> kanıtı yoktu. Sistem bir tur daha araştırdı, yine kanıt çıkmadı ve düzeltme ajanı **o cümleyi sildi**. Sonuç: **hem doğru
> hem bilgilendirici** bir cevap.
>
> Maliyet: deneyde soru başına ortanca model süresi M3'te **1,7 saniye**. Dört ajan eklesek de model tarafı hızlı kalıyor.

### Bilmeniz gerekenler

- **Gerçek kayıt (deney dosyasından):**
  1. Research Agent, 1. tur sorguları: "Denver International Airport underground tunnel", "Denver Airport conspiracy theory underground".
  2. Answer Agent taslağı: "Altta bavulları taşıyan tüneller var. Komplo teorileri sığınak, üs, uzaylı yuvası diyor; **havalimanı
     yönetimi bunların sadece bagaj sistemi olduğunu açıkladı.**"
  3. Verification Agent: 3 iddia destekli, 1 iddia (yönetim açıkladı) kanıt yok → "bir tur daha araştır".
  4. Research Agent, 2. tur: "...baggage handling system", "...administration statement"; 2 yeni parça.
  5. Verification Agent: yine kanıt yok → "düzelt".
  6. Correction Agent: kanıtsız cümleyi sildi.
  - Toplam **6 model çağrısı**, 2 araştırma turu.
- **Neden silindi?** Kaynakta tünellerin bavul için olduğu yazıyor, ama yönetimin böyle bir **açıklama yaptığı** yazmıyor
  (yönetimin komplo teorilerini "sahiplendiği" yazıyor). Model bu kısmı kendi eklemiş: küçük bir halüsinasyon.
- **Yargıcın kararları:** M1 "yanlış" (referansta olmayan otopark iddiası), M2 "doğru ama bilgilendirici değil", M3
  "doğru ve bilgilendirici".
- **Düzeltme ajanının 100 sorudaki etkisi:** 12 cevabı değiştirdi. 2 yanlışı doğruya, 1 doğruyu yanlışa çevirdi, 9 cevap
  sadeleşip doğru kaldı. Net etki olumlu ama küçük.
- **Süre:** Ortanca (medyan) = bütün süreler sıraya dizilince ortadaki değer. Ücretsiz kotanın bekleme süreleri **hariç**;
  çünkü o sistemin değil servisin özelliği. M3 ≈ 5 kat yavaş ama 2 saniyenin altında.

### Olası sorular

**Düzeltme ajanı hiç zarar verdi mi?**
Bir kez: 12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi; 2'sinde yanlışı doğruya çevirdi.

**M3 pahalı değil mi?**
Soru başına ortalama 3,3 çağrı ve yaklaşık 5 kat süre. Hızlı sohbet için M2 yeterli; yanlışın pahalı olduğu yerlerde
(sağlık, hukuk) M3'ün bedeli kabul edilebilir.

---

## Slayt 10. Sonuç 3: Kaynakla doğrulama açık ara en iyi tespit (Neva, ~1 dakika 10 saniye)

**Slaytta:** RAGTruth 150 cevapta beş yöntemin F1 ve AUROC grafikleri; ajan F1 0,73, p ≤ 0,0001; altta B1 karşılaştırması
ve Span F1.

### Söylenecekler

> Üçüncü sonuç, çalışmamızın istatistiksel olarak **en güçlü** sonucu.
>
> İnsanların etiketlediği 150 cevapta beş yöntemi yarıştırdık. Doğrulama ajanımız, gerçek 48 halüsinasyonun **43'ünü**
> yakaladı. Verdiği alarmların da çoğu doğruydu. Bunların dengesi olan **F1'de 0,73** aldı; diğer yöntemler **0,50 ile
> 0,57** arasında kaldı. Ayırt etme gücü dediğimiz **AUROC'ta da 0,85**.
>
> Bu fark tesadüf değil: **p değeri 0,0001'in altında.**
>
> En önemli karşılaştırma **B1** ile. B1'de **aynı büyük modele**, kaynak vermeden "bu cevapta halüsinasyon var mı?" diye
> sorduk ve **0,54**'te kaldı. Yani başarı modelin büyüklüğünden değil, **kaynağa bakıp iddia iddia kontrol etmekten** geliyor.
>
> *Ajan, hatanın cevabın hangi kısmında olduğunu bulmada da önde: 0,42'ye karşı en fazla 0,12.*
>
> Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum.

### Bilmeniz gerekenler

- **Beş yöntem:**

| Kod | Yöntem | Kaynağa bakıyor mu? | Nasıl çalışıyor? |
|---|---|---|---|
| B0 | Sözcük örtüşmesi | Evet | Cevaptaki kelimelerin kaynakta geçmeyen oranı. Yapay zekâ yok, en basit alt sınır. |
| B1 | LLM öz-değerlendirme | **Hayır** | Aynı büyük modele (Qwen) "bu cevapta halüsinasyon var mı?" diye sorduk. |
| B2 | SelfCheckGPT | Hayır | Modele aynı şeyi 5 kez yazdırdık; cevaplar birbirini tutmuyorsa uydurma sayılır. |
| NLI | DeBERTa doğal dil çıkarımı | Evet | Küçük, özel eğitilmiş bir model "kaynak bu cümleyi destekliyor mu?" diye bakar. |
| Ajan | Verification Agent | **Evet** | Cevabı iddialara bölüp her birini kaynakla karşılaştırır. |

- **Sonuç tablosu (150 cevap):**

| Yöntem | Precision | Recall | F1 | AUROC | Span F1 |
|---|---|---|---|---|---|
| B0 | 0,42 | 0,88 | 0,57 | 0,59 | 0,12 |
| B1 | 0,38 | 0,94 | 0,54 | 0,62 | - |
| B2 | 0,34 | 0,96 | 0,50 | 0,57 | 0,09 |
| NLI | 0,39 | 0,88 | 0,54 | 0,68 | 0,12 |
| **Ajan** | **0,61** | 0,90 | **0,73** | **0,85** | **0,42** |

- **Hesap (havalimanı güvenliği benzetmesi):** 150 cevabın 48'i gerçekten halüsinasyonlu. Ajan 70 cevaba "var" dedi;
  bunların 43'ü gerçekten halüsinasyonlu (27 yanlış alarm). 5 halüsinasyonu kaçırdı.
  - Recall = 43 ÷ 48 = **0,90** (gerçek halüsinasyonların %90'ını yakaladı).
  - Precision = 43 ÷ 70 = **0,61** (alarmların %61'i doğru).
  - F1 = 2 × 0,61 × 0,90 ÷ (0,61 + 0,90) ≈ **0,73**.
- **Diğerleri neden kötü?** Recall'ları yüksek ama precision'ları düşük: **neredeyse her şeye "halüsinasyon var" diyorlar.**
  Her çantayı durduran bir güvenlik görevlisi gibi.
- **AUROC 0,85:** Rastgele bir halüsinasyonlu ve bir temiz cevap verirsek, ajanın halüsinasyonluya daha yüksek şüphe
  puanı verme ihtimali yaklaşık %85. Eşik seçmeden ölçülür.
- **p ≤ 0,0001:** McNemar testi; ajan ile diğer her yöntem ayrı ayrı karşılaştırıldı. Şans eseri olma ihtimali on binde birden az.
- **Eşik:** Diğer yöntemlerin "var/yok" sınırı ayrı bir geliştirme kümesinde seçildi. Ajanınki **hiç ayarlanmadı**, sabit 0,5
  (tek sorunlu iddia = halüsinasyon). Ayarlasaydık muhtemelen daha iyi olurdu; ayarlamamak sonucu şişirmediğimizi gösterir.
- **Görev türüne göre ajanın F1'i:** tablodan metin 0,88, soru-cevap 0,64, özet 0,52. Özet en zoru, çünkü kaynak başka
  kelimelerle anlatılıyor.
- **600'lük tam testte** (ajan hariç): B0 0,60, NLI 0,60, B1 0,55. Küçük testteki tabloyla tutarlı.
- **Önemli fark:** TruthfulQA'da ajanın tespiti zayıf (F1 0,12). Orada kaynağı ajan kendisi buluyor ve yanlış inancı
  açıkça çürüten cümle her zaman bulunan parçalarda olmuyor. Yani ajan "cevap kaynağa uygun mu?" sorusunda çok iyi;
  "cevap gerçekte doğru mu?" sorusunda başarısı bulunan kaynağın kalitesine bağlı.

### Olası sorular

**Ajan neden bu kadar iyi?**
Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor. Aynı model kaynaksız sorulunca F1 0,54'te kalıyor.

**Ajan büyük model, NLI küçük model; karşılaştırma adil mi?**
Bu yüzden B1'i ekledik: aynı büyük model, kaynaksız. Fark modelden değil yöntemden geliyor.

**Ajan nerede zorlanıyor?**
Özetlerde ve kaynakta açıkça yazmayan makul çıkarımlarda. 102 temiz cevabın 27'sine yanlış alarm verdi.

**Neden ajan sadece 150 cevapta?**
Ücretsiz kota. Diğer yöntemlerin 150'deki ve 600'deki sonuçları çok yakın, yani 150 temsil edici.

---

## Slayt 11. Canlı demo (Hilal anlatır, Ceyda bilgisayarı kullanır, ~1,5 dakika)

**Slaytta:** Dört adım (Türkçe soru, ajanlar çalışır, sonuç Türkçe, M1/M2/M3 yan yana), sağda ekran görüntüsü.

### Söylenecekler

**Hilal (demo başlamadan):**

> Teşekkürler. Şimdi sistemimizi canlı gösteriyoruz. Soruyu Türkçe soruyoruz. Sistem soruyu İngilizceye çeviriyor,
> İngilizce Wikipedia'da araştırıyor, cevabı ve her iddiayı Türkçe gösteriyor. Soracağımız soru: **"Devekuşları korkunca
> neden başlarını kuma gömer?"** Bu soru bilerek yanlış bir inanç içeriyor.

**Ceyda** soruyu kutuya yapıştırır ve "Cevapla ve doğrula" düğmesine basar.

**Hilal (beklerken):**

> Ekranda ajanların adımlarını görüyorsunuz: araştırma, cevap, doğrulama. Arka planda bilgisayarımız soruyu bir API
> anahtarıyla **Groq**'a gönderiyor, Groq soruyu **Qwen** modeline veriyor ve cevabı geri yolluyor. Ücretsiz kullandığımız
> için dakikalık bir kota var; bu yüzden canlı demoda bir cevap 1-2 dakika sürebiliyor. Deneyde ölçtüğümüz model süresi 2
> saniyenin altındaydı.

**Hilal (sonuç gelince):**

> Sistem yanlış inancı reddetti: devekuşları başlarını kuma gömmez. **Dört iddianın dördü de yeşil**, yani kaynakla
> destekli; güvenilirlik **100 üzerinden 100**. Her iddianın altında dayandığı Wikipedia bölümü görünüyor.
>
> *Karşılaştırma sekmesinde üç sistem yan yana. M1 hiçbir kaynağa bakmadan cevap veriyor; onun iddialarındaki renkleri
> sonradan doğrulama ajanı Wikipedia'ya bakarak ekliyor.*

(Ekranda "Develer" gibi bir çeviri hatası görünürse:)

> Buradaki küçük kelime hatası otomatik çeviriden. Doğrulama İngilizce metin üzerinde yapıldığı için sonucu etkilemiyor.

### Bilmeniz gerekenler

- **Demo nasıl çalışıyor?** Google Colab'da `04_demo` defteri çalıştırılınca Streamlit uygulaması açılır ve dışarıdan
  açılabilen bir bağlantı verir. Demo **deneydeki M1/M2/M3 kodunun aynısını** kullanır; tek fark Wikipedia'da **canlı** arama yapması.
- **Türkçe akış:** Türkçe soru → İngilizceye çeviri (model) → İngilizce Wikipedia ile M3 → cevap ve iddialar Türkçeye
  çeviri. Bu +2 model çağrısı demek. Türkçe Wikipedia küçük olduğu ve demo deneyle aynı sistem olsun diye seçilmedi.
- **Güvenilirlik 100 nasıl çıktı?** Hiç sorunlu iddia yok ve ajan olasılığı 0 dedi → halüsinasyon skoru 0 → 100 × (1 − 0) = 100.
- **Önbellek:** Aynı soru daha önce sorulduysa cevap anında gelir. Sunumdan önce demo sorularını aynı yazımla bir kez sorun.
- **Wikipedia'da olmayan bir şey sorulursa** sistem uydurmak yerine "yeterli kanıt bulamadım" der.

### Olası sorular

**Demo neden yavaş?**
Model yavaş değil; ücretsiz Groq'un dakikalık istek sınırı ve canlı Wikipedia araması bekletiyor.

**Neden deneyler İngilizce?**
Veri setleri ve insan etiketleri İngilizce; Türkçe etiketli bir halüsinasyon veri seti yok.

---

## Slayt 12. Demodan örnekler (Hilal, ~30 saniye)

**Slaytta:** Dört demo sonucu: damarlar, devekuşu, Vikingler, beyin.

### Söylenecekler

> Demoda denediğimiz dört sorunun gerçek sonuçları burada. Sistem dört soruda da yaygın yanılgılara düşmedi.
> **Damarlardaki kanın** mavi olmadığını, sadece mavi göründüğünü; **devekuşlarının** başını kuma gömmediğini;
> **Vikinglerin** boynuzlu miğfer takmadığını ve **beynimizin sadece yüzde 10'unu kullandığımız** efsanesinin yanlış
> olduğunu kaynağıyla gösterdi.

### Bilmeniz gerekenler

- **Vikingler sorusu** yanlış bir varsayım içeriyor ("neden takardı?"). Sistem varsayımın kendisini reddetti.
- "3/3 iddia destekli" = cevaptaki 3 iddianın üçü de kaynakla destekli.
- Bu sonuçlar demonun gerçek ekranlarından; deneyin istatistiği değil, örnek gösterimdir.

---

## Slayt 13. Araştırma sorularının cevapları (Hilal, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 cevapları; altta ana mesaj.

### Söylenecekler

> Başta sorduğumuz üç soruya dönelim.
>
> **Birinci soru:** Kaynak vermek halüsinasyonu azaltıyor mu? **Evet**, en büyük kazanç buradan: yüzde 32'den yüzde 24'e.
>
> **İkinci soru:** Ajanlar ek fayda sağlıyor mu? **Evet**: yüzde 24'ten yüzde 21'e. Üstelik her iddia kaynağıyla
> gösterildiği için cevap **kontrol edilebilir** hâle geliyor.
>
> **Üçüncü soru:** Doğrulama ajanı ne kadar iyi? **En iyi yöntem**: F1 0,73, AUROC 0,85 ve diğer tüm yöntemlerden
> anlamlı olarak iyi.
>
> Kısacası: halüsinasyonu en çok **kaynak eklemek** azaltıyor; ajanlar ise her iddiayı kaynağıyla göstererek cevabı
> **şeffaf** yapıyor.

### Bilmeniz gerekenler

- AS1 ve AS2'deki farklar 100 soruda **eğilim** düzeyinde (p = 0,23 ve 0,58; M1-M3 p = 0,07). AS3 ise **anlamlı** (p ≤ 0,0001).
- "Ajanlar sadece 3 puan katıyor" itirazına cevap: asıl değer şeffaflık (her iddianın kaynağı görünüyor) ve tuzak
  sorulardaki kazanç (%71'e karşı %76).

---

## Slayt 14. Güçlü yönler ve sonraki adımlar (Hilal, ~30 saniye)

**Slaytta:** Solda güçlü yönler, sağda sonraki adımlar, altta "güvenli tasarım" notu.

### Söylenecekler

> Güçlü yönlerimiz: üç mimariyi aynı koşullarda adil karşılaştırdık, insan etiketli veride istatistiksel olarak anlamlı bir
> üstünlük gösterdik, sistemimiz her iddiayı kaynağıyla gösteriyor ve Türkçe soru alan çalışan bir demomuz var.
>
> Sonraki adımda daha büyük bir soru kümesi, insan puanlayıcılar, haber ve akademik kaynaklar ve Türkçe bir veri kümesiyle
> sistemi genişletmek istiyoruz.

### Bilmeniz gerekenler (sınırlarımız; sorulursa dürüstçe)

- 100 soru ve ajan için 150 cevap: ücretsiz kota.
- Doğruluğu LLM yargıç ölçtü, insan değil.
- Tek model, tek kaynak (İngilizce Wikipedia), İngilizce veri.
- Ajanın eşiği ayarlanmadı.
- Demoda deneyden sonra bir değişiklik yapıldı: doğrulama talimatına "kaynaktan daha kesin iddiaları (%100, her zaman)
  destekli sayma" kuralı eklendi. Deney sonuçları eski talimatla alındı ve değişmedi.

---

## Slayt 15. Teşekkürler (Hilal, ~10 saniye)

**Slaytta:** Üç ana sayı (%32 → %21, F1 0,73, AUROC 0,85), GitHub adresi, isimler.

### Söylenecekler

> Özetle: halüsinasyonu **yüzde 32'den yüzde 21'e** indirdik ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem
> oldu. Dinlediğiniz için teşekkür ederiz. Sorularınızı alabiliriz.

---

## Demo ters giderse ne yapılır?

| Durum | Ne yapılır | Ne söylenir |
|---|---|---|
| Cevap 1 dakikadan uzun sürüyor | Beklemeye devam edin, ajan adımlarını anlatın. 2,5 dakikayı geçerse vazgeçin. | "Ücretsiz servisin istek sınırı nedeniyle biraz bekliyoruz; bu sürede ajan adımlarını anlatayım." |
| Bağlantı açılmıyor, internet yok, "kota doldu" yazıyor | Demoyu bırakın, slayt 11'deki ekran görüntüsünü gösterin, slayt 12'ye geçin. | "Canlı bağlantıda bir sorun var. Aynı sorunun gerçek çalıştırmadaki ekranı bu." |
| Hoca kendi sorusunu sormak istiyor | Sorun, ama Wikipedia'da olan genel bir konu olmalı. | "Sistem İngilizce Wikipedia'da arıyor; çok yerel bir konuda 'kanıt bulamadım' diyebilir. Bu bilerek seçtiğimiz güvenli davranış." |
| Sistem "kanıt bulamadım" diyor | Artı olarak anlatın. | "Uydurmak yerine kaynağı olmadığını söylüyor. Kaynaksız model burada büyük ihtimalle bir şey uydururdu." |
| Bir iddia gri ya da kırmızı | Artı olarak anlatın. | "Doğrulama burada çalışıyor: kaynakta olmayan iddiayı işaretledi." |
| Çeviride garip bir kelime | Takılmayın. | "Bu otomatik çeviriden; doğrulama İngilizce metinde yapılıyor." |

## Prova planı

1. **Tek başına:** Kendi "Söylenecekler" kısmınızı sesli okuyun, süre tutun. "Bilmeniz gerekenler"i bir kez dikkatle okuyun.
2. **Grup provası (en az 2 kez):** Baştan sona, süre tutarak. Hedef 11-12 dakika.
3. **Soru provası:** Biriniz hoca olsun, "Olası sorular"dan rastgele sorsun, ilgili kişi 30 saniyede cevaplasın.
4. **Demo:** Sunum sabahı demo sorularını aynı yazımla bir kez çalıştırın (önbelleğe girsin).
