# Konuşma Metni: Ceyda Öztürk

**Slaytların:** 1, 2, 3, 4\
**Süre:** Slayt 1 (20 saniye), Slayt 2 (1 dakika 15 saniye), Slayt 3 (45 saniye), Slayt 4 (35 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Sunumu sen açıyorsun. Hoca "başlayabilirsiniz" deyince başla.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Kübra**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Demo sırasında (slayt 11) bilgisayarı sen kullanıyorsun: Hilal soruyu söyleyince soruyu kutuya yapıştır ve **"Cevapla ve doğrula"** düğmesine bas. Sonuç gelince yeşil iddiaları ve bir iddianın altındaki Wikipedia kaynağını fareyle göster. Sorular kısmında soruyu kimin cevaplayacağı belli değilse sen yönlendir.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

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

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Halüsinasyon tam olarak nedir?**

**Modelin doğru gibi görünen ama yanlış ya da kaynakta olmayan bilgi üretmesi.** İki türü var: gerçeklerle çelişmesi ve verilen kaynakla çelişmesi.

**Modeller neden halüsinasyon üretiyor?**

**Model bilgiyi bir ansiklopediden okumuyor, en olası kelimeleri tahmin ediyor.** Bilmediği konuda boş bırakmak yerine akıcı bir şey yazıyor; eğitim verisinde yanlış inanç çok geçiyorsa onu tekrarlıyor.

**Literatürdeki çalışmalardan farkınız ne?**

**Çoğu çalışma tek bir yöntem öneriyor.** Biz üç yaklaşımı aynı model, aynı veri ve aynı koşullarda yan yana koyduk.

**Tespit ile azaltma farkı ne?**

**Tespit, yanlışı bulmak (duman dedektörü).** Azaltma, yanlışın oluşmasını önlemek ya da düzeltmek. İkisini ayrı deneylerde ölçtük; M3 ikisini birlikte yapıyor.

**M1 cevabı nereden alıyor? Groq nedir?**

**M1 hiçbir kaynağa bakmıyor, modelin kendi hafızasından cevap veriyor.** Model Alibaba'nın eğittiği Qwen; Groq ise bu hazır modeli kendi hızlı sunucularında çalıştıran bir şirket. Kodumuz soruyu API anahtarıyla Groq'a gönderiyor, cevabı geri alıyor. Modelin bilgisi eğitim verisinden geliyor ve belli bir tarihte donmuş; canlı arama yapmıyor.

**Projenizi bir cümleyle anlatır mısınız?**

**Üç sistemi aynı koşullarda karşılaştırdık; halüsinasyon yüzde 32'den yüzde 21'e indi ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem oldu.**

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
