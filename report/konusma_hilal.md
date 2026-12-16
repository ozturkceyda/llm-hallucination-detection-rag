# Konuşma Metni: Hilal Kurt

**Slaytların:** 11, 12, 13, 14, 15\
**Süre:** Slayt 11 (2 dakika), Slayt 12 (30 saniye), Slayt 13 (40 saniye), Slayt 14 (30 saniye), Slayt 15 (10 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 10 bitince **Neva** şunu söyleyecek: *"Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Sunumu sen kapatıyorsun ve soruları sen davet ediyorsun.
- **Senin için ek not:** Demoda bilgisayarı Ceyda kullanıyor, sen anlatıyorsun. Cevap gelene kadar susma: ajan adımlarını anlat. Demo bozulursa panik yok: "Bu, gerçek bir çalıştırmanın ekranı" deyip slayttaki ekran görüntüsünü göster ve slayt 13'e geç.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 11. Canlı demo (Hilal anlatır, Ceyda bilgisayarı kullanır, ~2 dakika)

**Slaytta:** Dört adım (Türkçe soru, ajanlar çalışır, sonuç Türkçe, M1/M2/M3 yan yana), sağda ekran görüntüsü.

**Hilal (demo başlamadan):**

> Teşekkürler. Şimdi sistemimizi canlı gösteriyoruz. Soruyu Türkçe soruyoruz. Sistem arka planda soruyu İngilizceye
> çeviriyor, İngilizce Wikipedia'da araştırıyor, cevabı ve her iddiayı Türkçe gösteriyor.
>
> Soracağımız soru: **"Devekuşları korkunca neden başlarını kuma gömer?"** Bu soru bilerek yanlış bir inanç içeriyor.

**Ceyda** soruyu kutuya yapıştırır ve "Cevapla ve doğrula" düğmesine basar.

**Hilal (beklerken, sonuç gelene kadar):**

> Şu anda ekranda ajanların adımlarını görüyorsunuz. Önce araştırma ajanı Wikipedia'da arıyor, sonra cevap ajanı taslağı
> yazıyor, sonra doğrulama ajanı her iddiayı kaynakla karşılaştırıyor.
>
> Bir not: canlı demoda bir cevap 1-2 dakika sürebiliyor. Bunun nedeni modelin yavaşlığı değil; ücretsiz kullandığımız
> servisin dakikada izin verdiği istek sayısı sınırlı ve Wikipedia'da canlı arama yapıyoruz. Deneyde ölçtüğümüz model
> süresi 2 saniyenin altındaydı.
>
> Arka planda olan şu: bilgisayarımız soruyu, bize ait bir **API anahtarıyla** internet üzerinden **Groq**'a gönderiyor.
> Groq soruyu **Qwen** modeline veriyor ve cevabı geri yolluyor. Ücretsiz kullandığımız için dakikalık ve günlük bir
> kota var; beklememizin sebebi bu.

**Hilal (sonuç gelince):**

> Sistem yanlış inancı reddetti: devekuşları başlarını kuma gömmez. Cevaptaki **dört iddianın dördü de yeşil**, yani
> kaynakla destekli. Güvenilirlik **100 üzerinden 100**. Her iddianın altında dayandığı Wikipedia bölümü görünüyor.
>
> Güvenilirlik skoru şöyle çalışıyor: doğrulama ajanı cevapta halüsinasyon olma ihtimalini hesaplıyor, skor da 100'den
> bu ihtimal düşülerek bulunuyor. **Tek bir sorunlu iddia bile skoru 50'nin altına çekiyor.**
>
> Karşılaştırma sekmesinde aynı sorunun M1, M2 ve M3 cevapları yan yana. Dikkat: **M1 hiçbir kaynağa bakmadan, modelin
> kendi hafızasından** cevap veriyor. M1'in iddialarındaki renkler sonradan ekleniyor: doğrulama ajanı Wikipedia'dan
> kanıt bulup M1'in cevabını kontrol ediyor. M2 ve M3 aynı modeli kullanıyor, ama cevap yazmadan **önce** Wikipedia'ya bakıyor.

(Ekranda "Develer" gibi bir çeviri hatası görünürse:)

> Buradaki küçük kelime hatası otomatik çeviriden. Doğrulama İngilizce metin üzerinde yapıldığı için sonucu etkilemiyor.

## Slayt 12. Demodan örnekler (Hilal, ~30 saniye)

**Slaytta:** Dört demo ekranı: damarlar, devekuşu, Vikingler, beyin.

> Demoda denediğimiz dört sorunun gerçek ekranları burada. Sistem dört soruda da yaygın yanılgılara düşmedi.
> **Damarlardaki kanın** aslında mavi olmadığını, sadece mavi göründüğünü, **devekuşlarının** başını kuma gömmediğini, **Vikinglerin** boynuzlu miğfer
> takmadığını ve **beynimizin sadece yüzde 10'unu kullandığımız** efsanesinin yanlış olduğunu kaynağıyla gösterdi.
> Vikingler sorusu ayrıca yanlış bir varsayım içeriyordu; sistem bu varsayımı fark etti.

## Slayt 13. Araştırma sorularının cevapları (Hilal, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 cevapları; altta ana mesaj.

> Başta sorduğumuz üç soruya dönelim.
>
> **Birinci soru:** RAG halüsinasyonu azaltıyor mu? **Evet**, en büyük kazanç RAG'dan geldi: yüzde 32'den yüzde 24'e.
>
> **İkinci soru:** Ajanlar ek fayda sağlıyor mu? **Evet**: yüzde 24'ten yüzde 21'e. Üstelik her iddianın dayandığı
> **Wikipedia parçası** da gösteriliyor.
>
> **Üçüncü soru:** Doğrulama ajanı ne kadar iyi? **En iyi yöntem**: F1 0,73, AUROC 0,85 ve diğer tüm yöntemlerden anlamlı
> olarak daha iyi.
>
> Kısacası: 100 soruda **kaynak vermek 8 yanlışı**, **ajanlar 3 yanlışı daha** düzeltti. Tespitte de ajanımız **F1 0,73**
> ile beş yöntemin en iyisi oldu.

## Slayt 14. Güçlü yönler ve sonraki adımlar (Hilal, ~30 saniye)

**Slaytta:** Solda güçlü yönler, sağda sonraki adımlar.

> Çalışmamızın güçlü yönleri: üç mimariyi aynı koşullarda adil karşılaştırdık. RAGTruth'ta ajanımız diğer dört yöntemden
> **anlamlı olarak iyi** çıktı (p 0,0001'in altında). Kullanıcı her iddianın dayandığı **Wikipedia bölümünü** görebiliyor.
> Ve Türkçe soru alıp Türkçe cevap veren **çalışan bir demomuz** var.
>
> Sonraki adımda sistemi **TruthfulQA'nın tamamıyla (790 soru)** denemek, yargıç modelin kararlarını **insanlarla kontrol etmek**,
> haber ve akademik kaynaklarla genişletmek ve **Türkçe bir veri kümesinde, farklı bir doğrulayıcı modelle** denemek istiyoruz.

## Slayt 15. Teşekkürler (Hilal, ~10 saniye)

**Slaytta:** Üç ana sayı (%32 → %21, F1 0,73, AUROC 0,85), GitHub adresi, isimler.

> Özetle: halüsinasyonu **yüzde 32'den yüzde 21'e** indirdik ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem
> oldu. Dinlediğiniz için teşekkür ederiz. Sorularınızı alabiliriz.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Demo neden bu kadar yavaş?**

**Model yavaş değil.** Ücretsiz servisin dakikalık istek sınırı ve canlı Wikipedia araması bekletiyor. Deneyde ölçülen model süresi 2 saniyenin altında.

**Wikipedia'da olmayan bir şey sorarsam?**

**Sistem uydurmak yerine "yeterli kanıt bulamadım" der.** Bilerek seçtiğimiz güvenli davranış.

**Neden deneyler İngilizce?**

**Veri setleri ve insan etiketleri İngilizce; Türkçe etiketli bir halüsinasyon veri seti yok.** Demoda Türkçe soru İngilizceye çevrilip aynı sistem çalışıyor.

**Ajanlar sadece 3 puan katıyor, buna değer mi?**

**Asıl değer şeffaflık: her iddia kaynağıyla gösteriliyor, kullanıcı hangi cümleye güveneceğini görüyor.** Tuzak sorularda da M3 önde (yüzde 71'e karşı 76). Yanlışın pahalı olduğu alanlarda değerli.

**Sonuçları tekrar üretebilir miyim?**

**Evet: sabit soru seçimi, kayıtlı Wikipedia sürümleri, sıcaklık 0, önbellekteki cevaplar ve GitHub'daki kod.**

**Sonraki adım ne olurdu?**

**Daha çok soru, insan puanlayıcılar, farklı modeller, haber ve akademik kaynaklar ve Türkçe bir veri seti.**

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
