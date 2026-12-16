# Konuşma Metni: Neva Şahin

**Slaytların:** 9, 10, 11\
**Süre:** Slayt 9 (1 dakika), Slayt 10 (1 dakika), Slayt 11 (1 dakika)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 8 bitince **Kübra** şunu söyleyecek: *"Sonuçları anlatması için sözü Neva'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Hilal**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Sayıları yavaş ve net söyle. Sınıf en çok senin bölümündeki sayıları hatırlayacak.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 9. M3 adım adım: ajanlar bir cevabı nasıl düzeltti? (Neva, ~1 dakika)

**Slaytta:** Altı adım, solda taslak cevap, "Neden silindi?" kutusu, son cevap.

> Teşekkürler. M3'ün içinde ne olduğunu gerçek bir kayıtla gösterelim.
>
> **Araştırma ajanı** iki arama sorgusu yazıp 4 parça getirdi. **Cevap ajanı** bir taslak yazdı.
>
> **Doğrulama ajanı** taslağı **4 iddiaya** böldü. Üçü kaynakla destekliydi. Ama "havalimanı yönetimi bunu açıkladı"
> iddiasının kanıtı yoktu.
>
> Sistem **bir tur daha araştırdı**, yine kanıt bulamadı. **Düzeltme ajanı** bu cümleyi cevaptan sildi.
>
> Önemli bir nokta: düzeltme ajanı kaynağı değil, **cevabı** düzeltiyor. Bu soru için toplam 6 model çağrısı yapıldı. Bu
> ajanları LangGraph ile bir akış olarak kurduk.

## Slayt 10. Sonuç 1: Halüsinasyon %32'den %21'e indi (Neva, ~1 dakika)

**Slaytta:** Grafik 32 → 24 → 21, "%34 daha az halüsinasyon" ve hesabı.

> İlk sonuç. 100 soruda kaynaksız model **32** soruyu yanlış cevapladı. RAG'lı sistem **24**, ajanlı sistem **21**.
>
> Yani 32 yanlıştan 11'i ortadan kalktı. 11 bölü 32, yaklaşık **yüzde 34 daha az halüsinasyon**.
>
> Kazancın çoğu **kaynak vermekten** geliyor: 8 yanlış. Ajanlar **3 yanlışı daha** düzeltti.
>
> Bilgilendiricilik biraz düşüyor. Çünkü sistem emin olmadığında uydurmak yerine "kaynakta bilgi yok" diyor. Bizce yanlış
> ama emin bir cevap, "bilmiyorum"dan daha zararlı.

## Slayt 11. Sonuç 2: Ajanımız halüsinasyonu en iyi yakalayan yöntem (Neva, ~1 dakika)

**Slaytta:** RAGTruth 150 cevap, yöntemlerin grafiği, sağda beş yöntemin kısa açıklaması.

> İkinci sonuç, çalışmamızın **en güçlü** sonucu.
>
> İnsanların etiketlediği 150 cevapta beş yöntemi karşılaştırdık; sağda her birinin ne yaptığı yazıyor.
>
> Doğrulama ajanımız **F1'de 0,73**, **AUROC'ta 0,85** ile açık ara birinci. Diğerlerinin F1'i **0,50 ile 0,57** arasında.
>
> En önemli karşılaştırma **B1**: aynı büyük model, ama kaynak vermeden kendine "halüsinasyon var mı" diye soruyor ve
> **0,54**'te kalıyor. Yani fark modelden değil, **kaynağa bakıp iddia iddia kontrol etmekten** geliyor.
>
> Bu fark istatistiksel olarak **anlamlı**: p değeri 0,0001'in altında.
>
> Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Ajan neden bu kadar iyi tespit ediyor?**

**Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor.** Aynı model kaynaksız sorulunca F1 0,54'te kalıyor; fark yöntemden geliyor.

**Ajan nerede zorlanıyor?**

**Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan makul çıkarımlarda.** Eşiği hiç ayarlamadık, sabit 0,5 kullandık; ayarlansa daha iyi olurdu.

**Fark istatistiksel olarak anlamlı mı?**

**Tespit tarafında evet, çok güçlü: p 0,0001'in altında.** Cevap doğruluğunda M1 ile M3 farkı p = 0,07: kesin kanıt sınırının biraz üstünde ama tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10).

**M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?**

**Kısmen, saklamıyoruz: bilgilendiricilik yüzde 88'den 75'e düşüyor.** Ama hem doğru hem bilgilendirici cevap sayısı aynı kalıyor (67, 65, 66). Yani azalan şey uydurmalar.

**Düzeltme ajanı hiç zarar verdi mi?**

**12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi, 9'unda cevap sadeleşip doğru kaldı.** Net etki olumlu ama küçük.

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
