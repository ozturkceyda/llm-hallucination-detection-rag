# Konuşma Metni: Ceyda Öztürk

**Slaytların:** 1, 2, 3, 4\
**Süre:** Slayt 1 (20 saniye), Slayt 2 (1 dakika), Slayt 3 (1 dakika), Slayt 4 (45 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Sunumu sen açıyorsun. Hoca "başlayabilirsiniz" deyince başla.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Kübra**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Demo sırasında (slayt 11) bilgisayarı sen kullanıyorsun: Hilal soruyu söyleyince soruyu kutuya yapıştır ve **"Cevapla ve doğrula"** düğmesine bas. Sonuç gelince yeşil iddiaları ve bir iddianın altındaki Wikipedia kaynağını fareyle göster. Sorular kısmında soruyu kimin cevaplayacağı belli değilse sen yönlendir.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 1. Başlık (Ceyda, ~20 saniye)

**Slaytta:** Proje adı, grup üyeleri, sağda "iddia bazında doğrulama" kartı (yeşil, kırmızı, gri).

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Projemizde büyük dil modellerinin uydurma bilgi üretmesini,
> yani **halüsinasyonu**, ölçtük ve azaltmaya çalıştık. Bunun için **üç sistem** kurduk ve aynı sorularla karşılaştırdık.
> Şimdi adım adım ne yaptığımızı anlatacağız.

## Slayt 2. Problem ve amacımız (Ceyda, ~1 dakika)

**Slaytta:** Halüsinasyon tanımı, Denver örneği, sağda üç araştırma sorusu (AS1, AS2, AS3).

> Halüsinasyon, modelin **doğru gibi görünen ama uydurma** bir bilgi vermesi.
>
> Soldaki örnek bizim deneyimizden. Modele "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynaksız model, yarım
> kalmış bir yeraltı otoparkı ve hiç bitirilmemiş bir maglev treni için tüneller olduğunu söyledi. Çok akıcı, çok emin ve
> **yanlış**. Gerçekte tüneller **bavul taşımak** için kullanılıyor.
>
> Model bu cevabı nereden buldu? Hiçbir yere bakmadı; **tamamen kendi hafızasından** yazdı. Bilgisi eğitimde okuduğu
> metinlerden geliyor ve belli bir tarihte donmuş durumda. Bilmediği yerde boşluğu akıcı bir uydurmayla dolduruyor.
>
> Bu yüzden üç soru sorduk. **Bir:** modele Wikipedia'dan kaynak vermek halüsinasyonu azaltır mı? **İki:** cevabı kontrol
> eden ajanlar eklemek ek fayda sağlar mı? **Üç:** doğrulama ajanımız halüsinasyonlu cevabı ne kadar iyi yakalar?

## Slayt 3. Projede adım adım ne yaptık? (Ceyda, ~1 dakika)

**Slaytta:** Beş adım ve her adımda kullanılan araçlar.

> Projeyi beş adımda yaptık.
>
> **Birinci adım:** veri setlerini inceledik ve seçtik.
>
> **İkinci adım:** Wikipedia'dan bir bilgi kaynağı kurduk. **376 sayfayı** yaklaşık 100 kelimelik **32 bin parçaya**
> böldük ve aranabilir hâle getirdik.
>
> **Üçüncü adım:** üç sistemi kodladık. Modelimiz Alibaba'nın eğittiği **Qwen**. Onu **Groq** adlı bir şirketin
> sunucularında, internet üzerinden çalıştırdık. Groq modeli eğitmiyor, sadece hızlıca çalıştırıyor; biz de soruyu bir API
> anahtarıyla gönderip cevabı geri alıyoruz.
>
> **Dördüncü adım:** deneyleri ücretsiz Google Colab'da çalıştırdık.
>
> **Beşinci adım:** sonuçları ölçtük ve birazdan göstereceğimiz Türkçe demoyu kurduk. Bütün kod ve sonuçlar GitHub'da.

## Slayt 4. Kullandığımız veri setleri (Ceyda, ~45 saniye)

**Slaytta:** TruthfulQA, RAGTruth, altta "HaluEval neden elendi? %94,5".

> İki veri seti kullandık.
>
> **TruthfulQA**, insanların sık yanıldığı tuzaklı sorulardan oluşuyor; her sorunun doğru cevabı var. Kaynağı Wikipedia
> olan 474 sorudan **100 soru** seçtik ve sistemlerin cevap doğruluğunu ölçtük.
>
> **RAGTruth**'ta ise modellerin yazdığı cevaplardaki uydurma kısımları **insanlar tek tek işaretlemiş**. Bunu halüsinasyonu
> ne kadar iyi yakaladığımızı ölçmek için kullandık. 150 cevabın **48'i** halüsinasyonlu.
>
> HaluEval'i de inceledik. Ama sadece "uzun cevap halüsinasyondur" diyen tek satırlık bir kural bile **yüzde 94,5** doğru
> tahmin etti. Yani veri setinde bir kısayol var; bu yüzden onu kullanmadık.
>
> Bilgi kaynağımızı anlatması için sözü Kübra'ya bırakıyorum.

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
