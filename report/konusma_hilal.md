# Konuşma Metni: Hilal Kurt

**Slaytların:** 11, 12, 13, 14, 15\
**Süre:** Slayt 11 (1,5 dakika), Slayt 12 (30 saniye), Slayt 13 (40 saniye), Slayt 14 (30 saniye), Slayt 15 (10 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 10 bitince **Neva** şunu söyleyecek: *"Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Sunumu sen kapatıyorsun ve soruları sen davet ediyorsun.
- **Senin için ek not:** Demoda bilgisayarı Ceyda kullanıyor, sen anlatıyorsun. Cevap gelene kadar susma: ajan adımlarını anlat. Demo bozulursa panik yok: "Bu, gerçek bir çalıştırmanın ekranı" deyip slayttaki ekran görüntüsünü göster ve slayt 12'ye geç.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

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

## Slayt 15. Teşekkürler (Hilal, ~10 saniye)

**Slaytta:** Üç ana sayı (%32 → %21, F1 0,73, AUROC 0,85), GitHub adresi, isimler.

### Söylenecekler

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
