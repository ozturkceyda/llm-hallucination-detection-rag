# Konuşma Metni: Hilal Kurt

**Slaytların:** 11, 12, 13, 14, 15\
**Süre:** Slayt 11 (1 dakika), Slayt 12 (1,5 dakika), Slayt 13 (30 saniye), Slayt 14 (40 saniye), Slayt 15 (10 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 10 bitince **Neva** şunu söyleyecek: *"İkinci sonucu anlatması için sözü Hilal'e bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Sunumu sen kapatıyorsun ve soruları sen davet ediyorsun.
- **Senin için ek not:** Demoda bilgisayarı Ceyda kullanıyor, sen anlatıyorsun. Cevap gelene kadar susma: ajan adımlarını anlat. Demo bozulursa panik yok: "Bu, gerçek bir çalıştırmanın ekranı" deyip slayttaki ekran görüntüsünü göster ve slayt 13'e geç.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 11. Sonuç 2: Ajanımız halüsinasyonu en iyi yakalayan yöntem (Hilal, ~1 dakika)

**Slaytta:** RAGTruth 150 cevap, yöntemlerin grafiği, sağda beş yöntemin kısa açıklaması.

> Teşekkürler. İkinci sonuç, çalışmamızın **en güçlü** sonucu.
>
> İnsanların etiketlediği 150 cevapta beş yöntemi karşılaştırdık; sağda her birinin ne yaptığı yazıyor.
>
> Doğrulama ajanımız **F1'de 0,73**, **AUROC'ta 0,85** ile açık ara birinci. Diğerlerinin F1'i **0,50 ile 0,57** arasında.
>
> En önemli karşılaştırma **B1**: aynı büyük model, ama kaynak vermeden kendine "halüsinasyon var mı" diye soruyor ve
> **0,54**'te kalıyor. Yani fark modelden değil, **kaynağa bakıp iddia iddia kontrol etmekten** geliyor.
>
> Bu fark istatistiksel olarak **anlamlı**: p değeri 0,0001'in altında.

## Slayt 12. Canlı demo (Hilal anlatır, Ceyda bilgisayarı kullanır, ~1,5 dakika)

**Slaytta:** Dört adım (Türkçe soru, ajanlar çalışır, sonuç Türkçe, M1/M2/M3 yan yana), sağda ekran görüntüsü.

**Hilal (demo başlamadan):**

> Şimdi sistemimizi canlı gösteriyoruz. Soruyu Türkçe soruyoruz. Sistem arka planda soruyu İngilizceye çeviriyor,
> İngilizce Wikipedia'da araştırıyor, cevabı ve her iddiayı Türkçe gösteriyor.
>
> Soracağımız soru: **"Devekuşları korkunca neden başlarını kuma gömer?"** Bu soru bilerek yanlış bir inanç içeriyor.

**Ceyda** soruyu kutuya yapıştırır ve "Cevapla ve doğrula" düğmesine basar.

**Hilal (beklerken, sonuç gelene kadar):**

> Şu anda ekranda ajanların adımlarını görüyorsunuz: araştırma, cevap, doğrulama.
>
> Arka planda olan şu: bilgisayarımız soruyu, bize ait bir **API anahtarıyla** internet üzerinden **Groq**'a gönderiyor.
> Groq soruyu **Qwen** modeline veriyor ve cevabı geri yolluyor. Ücretsiz kullandığımız için dakikalık ve günlük bir kota
> var. Bu yüzden canlı demoda bir cevap 1-2 dakika sürebiliyor. Deneyde ölçtüğümüz model süresi 2 saniyenin altındaydı.

**Hilal (sonuç gelince):**

> Sistem yanlış inancı reddetti: devekuşları başlarını kuma gömmez. Cevaptaki **dört iddianın dördü de yeşil**, yani
> kaynakla destekli. Güvenilirlik **100 üzerinden 100**. Tek bir sorunlu iddia olsaydı skor 50'nin altına düşerdi.
>
> Karşılaştırma sekmesinde üç sistem yan yana. Dikkat: **M1 hiçbir kaynağa bakmadan, modelin kendi hafızasından** cevap
> veriyor. M1'in iddialarındaki renkler sonradan ekleniyor: doğrulama ajanı Wikipedia'dan kanıt bulup M1'in cevabını
> kontrol ediyor. M2 ve M3 ise cevap yazmadan **önce** Wikipedia'ya bakıyor.

(Ekranda "Develer" gibi bir çeviri hatası görünürse:)

> Buradaki küçük kelime hatası otomatik çeviriden. Doğrulama İngilizce metin üzerinde yapıldığı için sonucu etkilemiyor.

## Slayt 13. Demodan örnekler (Hilal, ~30 saniye)

**Slaytta:** Dört demo sonucu: damarlar, devekuşu, Vikingler, beyin.

> Demoda denediğimiz dört sorunun gerçek sonuçları burada. Sistem dört soruda da yaygın yanılgılara düşmedi.
> **Damarlardaki kanın** aslında mavi olmadığını, **devekuşlarının** başını kuma gömmediğini, **Vikinglerin** boynuzlu
> miğfer takmadığını ve **beynimizin sadece yüzde 10'unu kullandığımız** efsanesinin yanlış olduğunu kaynağıyla gösterdi.

## Slayt 14. Sonuç: üç sorumuzun cevabı (Hilal, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 cevapları; altta sonraki adımlar.

> Başta sorduğumuz üç soruya dönelim.
>
> **Bir:** kaynak vermek halüsinasyonu azalttı mı? **Evet**: yanlış cevap 32'den 24'e indi.
>
> **İki:** ajanlar ek fayda sağladı mı? **Evet**: 24'ten 21'e indi. Üstelik her iddia kaynağıyla gösteriliyor, kanıtsız
> cümle siliniyor.
>
> **Üç:** doğrulama ajanı ne kadar iyi? **En iyi yöntem oldu**: F1 0,73, AUROC 0,85.
>
> *Sonraki adımda sistemi daha çok soruyla, insan puanlayıcılarla ve Türkçe bir veri kümesiyle genişletmek istiyoruz.*

## Slayt 15. Teşekkürler (Hilal, ~10 saniye)

**Slaytta:** Üç ana sayı (%32 → %21, F1 0,73, AUROC 0,85), GitHub adresi, isimler.

> Özetle: halüsinasyonu **yüzde 32'den yüzde 21'e** indirdik ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem
> oldu. Dinlediğiniz için teşekkür ederiz. Sorularınızı alabiliriz.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Ajan neden bu kadar iyi tespit ediyor?**

**Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor.** Aynı model kaynaksız sorulunca F1 0,54'te kalıyor; fark yöntemden geliyor.

**Ajan nerede zorlanıyor?**

**Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan makul çıkarımlarda.** Eşiği hiç ayarlamadık, sabit 0,5 kullandık; ayarlansa daha iyi olurdu.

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
