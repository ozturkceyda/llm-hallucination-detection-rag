# Konuşma Metni: Ceyda Öztürk

**Slaytların:** 1, 2, 3, 4\
**Süre:** Slayt 1 (30 saniye), Slayt 2 (1,5 dakika), Slayt 3 (40 saniye), Slayt 4 (40 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Sunumu sen açıyorsun. Hoca "başlayabilirsiniz" deyince başla.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Kübra**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Demo sırasında (slayt 11) bilgisayarı sen kullanıyorsun: Hilal soruyu söyleyince soruyu kutuya yapıştır ve **"Cevapla ve doğrula"** düğmesine bas. Sonuç gelince yeşil iddiaları ve bir iddianın altındaki Wikipedia kaynağını fareyle göster. Sorular kısmında soruyu kimin cevaplayacağı belli değilse sen yönlendir.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 1. Başlık (Ceyda, ~30 saniye)

**Slaytta:** Proje adı, grup üyeleri, sağda "iddia bazında doğrulama" kartı (yeşil, kırmızı, gri).

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Projemiz büyük dil modellerinin uydurma bilgi üretmesi,
> yani **halüsinasyon** üzerine. Bu sorunu **tespit eden** ve **azaltan** üç sistemi aynı koşullarda karşılaştırdık.
> Sağdaki kart, sistemimizin yaptığı işi özetliyor: cevabı küçük iddialara bölüyor ve her birini kaynakla kontrol
> ediyor. Sunum boyunca bu üç renk aynı anlama geliyor: **yeşil doğru, kırmızı yanlış, gri doğrulanamadı**.

## Slayt 2. Problem (Ceyda, ~1,5 dakika)

**Slaytta:** Halüsinasyonun tanımı, iki türü, sağda Denver Havalimanı örneği.

> ChatGPT gibi büyük dil modelleri çok akıcı yazıyor. Ama bazen gerçekte olmayan bir bilgiyi de aynı güvenle söylüyorlar.
> Buna **halüsinasyon** diyoruz.
>
> Halüsinasyonun iki türü var. Birincisi, cevabın **gerçeklerle çelişmesi**. İkincisi, modele bir kaynak verdiğimiz hâlde
> cevabın **o kaynakla çelişmesi** ya da kaynakta olmayan bir şey söylemesi.
>
> Sağdaki örnek tamamen bizim deneyimizden. Modele "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynak
> verilmeyen model, yarım kalmış dev bir otopark ve maglev treni için tüneller olduğunu söyledi. Cümle çok akıcı, çok emin
> ve **yanlış**. Doğrusu: tüneller **bavul taşımak** için. Bizim sistemimiz kaynağa baktı ve bu doğru cevabı buldu.
>
> Bu tek bir örnek değil: kaynaksız model **100 tuzaklı sorudan 32'sine** yanlış cevap verdi.
>
> Peki kaynaksız model bu cevabı nereden buldu? Hiçbir yere bakmadı; **tamamen kendi hafızasından** yazdı. Bu model
> Alibaba'nın eğittiği **Qwen**. Biz onu **Groq** adlı bir şirketin sunucularında, internet üzerinden çalıştırıyoruz.
> Groq modeli eğitmiyor, sadece hızlıca çalıştırıyor. Modelin bilgisi eğitimde okuduğu metinlerden geliyor ve belli bir
> tarihte donmuş durumda; canlı arama yapmıyor. Bilmediği yerde de boşluğu akıcı bir uydurmayla dolduruyor.
>
> Sağlık, hukuk ya da eğitim gibi alanlarda bu tür emin ama yanlış cevaplar ciddi zarar verebilir. Projemizin çıkış noktası bu.

## Slayt 3. Amaç ve araştırma soruları (Ceyda, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 kutuları.

> Üç soruya cevap aradık.
>
> **Birinci soru:** Modele dış bir kaynak, yani Wikipedia eklemek, halüsinasyonu azaltıyor mu? Buna RAG diyoruz. Bunu
> **M1 ile M2'yi** aynı **100 TruthfulQA sorusunda** karşılaştırarak ölçtük.
>
> **İkinci soru:** RAG'in üstüne ajanlar eklemek ek bir fayda sağlıyor mu, bunun bedeli ne? Bunu da **M2 ile M3'ü** aynı
> 100 soruda karşılaştırarak ölçtük.
>
> **Üçüncü soru:** Doğrulama ajanımız halüsinasyonlu cevapları ne kadar iyi yakalıyor? Bunu insanların etiketlediği
> **150 RAGTruth cevabıyla** ölçtük.
>
> İlk iki soru halüsinasyonu **azaltmakla**, üçüncüsü onu **tespit etmekle** ilgili. Bu ikisini ayrı ayrı ölçtük.

## Slayt 4. İlgili çalışmalar (Ceyda, ~40 saniye)

**Slaytta:** Tespit, azaltma, doğrulama ve ajanlar kartları; her kartın altında "Bizde: ..." satırı.

> Literatürde üç ana yaklaşım var.
>
> Birincisi halüsinasyonu **tespit eden** yöntemler, örneğin SelfCheckGPT. **Bizde:** bunları karşılaştırma yöntemi olarak
> çalıştırdık.
>
> İkincisi modele dış kaynak vererek halüsinasyonu **azaltan** RAG yöntemleri. **Bizde:** bu, M2 sistemimiz; model artı
> Wikipedia'dan en yakın 4 parça.
>
> Üçüncüsü modelin kendi cevabını adım adım **doğruladığı** ajan yöntemleri. **Bizde:** bu, M3; araştır, cevapla, doğrula,
> düzelt diye çalışan 4 ajan.
>
> Çoğu çalışma tek bir yöntem öneriyor. **Bizim farkımız**, bu üç yaklaşımı yan yana koymamız: **aynı model**
> (qwen3.8-27b), **aynı 100 soru** ve **aynı Wikipedia kaynağı**.
>
> Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum.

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
