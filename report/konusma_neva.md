# Konuşma Metni: Neva Şahin

**Slaytların:** 8, 9, 10\
**Süre:** Slayt 8 (1 dakika 10 saniye), Slayt 9 (1 dakika), Slayt 10 (1 dakika 15 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 7 bitince **Kübra** şunu söyleyecek: *"Sonuçları anlatması için sözü Neva'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Hilal**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Sayıları yavaş ve net söyle. Sınıf en çok senin bölümündeki sayıları hatırlayacak.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 8. Sonuç 1: Halüsinasyon %32'den %21'e indi (Neva, ~1 dakika 10 saniye)

**Slaytta:** Halüsinasyon oranı grafiği %32 → %24 → %21, sağda "%34 daha az".

> Teşekkürler. İlk sonucumuz cevap doğruluğu.
>
> Kaynaksız modelde, yani M1'de, cevapların **yüzde 32'si** halüsinasyon içeriyordu. Wikipedia eklediğimizde bu **yüzde
> 24'e** indi. Ajanları eklediğimizde **yüzde 21'e** indi. Başka bir deyişle doğruluk **yüzde 68'den yüzde 79'a** çıktı.
>
> Toplamda M3, kaynaksız modele göre halüsinasyonları **yaklaşık üçte bir**, yani **yüzde 34** azalttı. Kazancın büyük
> kısmı RAG'dan geliyor, ajanlar üstüne 3 puan daha ekliyor.
>
> Bir de güvenli davranış var: sistem emin olmadığında uydurmak yerine "kaynakta bu bilgi yok" diyor. Bizce yanlış ama
> emin bir cevap, "bilmiyorum" demekten çok daha zararlı.

## Slayt 9. Sonuç 2: Ajanlar bir cevabı nasıl düzeltti? (Neva, ~1 dakika)

**Slaytta:** Denver örneği, M1 / M2 / M3 kutuları, altta süreler (0,26 / 0,34 / 1,69 sn).

> Ajanların nasıl çalıştığını aynı Denver örneğiyle gösterelim.
>
> **M1** uyduruyor: maglev treni ve yarım kalmış otopark. **M2** "kaynaklarda bilgi yok" diyor; yanlış değil ama işe de
> yaramıyor.
>
> **M3**'te araştırma ajanı daha iyi arama yapıyor ve havalimanının altındaki **bagaj tünellerini** buluyor. Doğrulama
> ajanı cevaptaki **dört iddiadan üçünü** kaynakla destekli buluyor, birini kanıtsız buluyor. Bir tur daha araştırıyor,
> yine kanıt çıkmıyor ve düzeltme ajanı o cümleyi siliyor. Sonuç: hem **doğru** hem **işe yarar** bir cevap.
>
> Maliyete gelince: deneyde soru başına ölçülen medyan model süresi M3'te **1,7 saniye**. Dört ajan eklesek de model
> tarafı hızlı kalıyor.

## Slayt 10. Sonuç 3: Kaynakla doğrulama açık ara en iyi tespit (Neva, ~1 dakika 15 saniye)

**Slaytta:** RAGTruth 150 cevap, F1 0,73, p ≤ 0,0001, yöntemler grafiği.

> Üçüncü sonuç, çalışmamızın istatistiksel olarak **en güçlü** sonucu.
>
> İnsanların etiketlediği 150 cevapta, doğrulama ajanımızın halüsinasyonu yakalama başarısı, yani **F1 skoru,
> 0,73**. Diğer yöntemler **0,50 ile 0,57** arasında kaldı. Ayırt etme gücü dediğimiz **AUROC'ta da 0,85** aldı.
>
> Bu fark tesadüf değil: istatistik testinde **p değeri 0,0001'in altında**, yani fark **anlamlı**.
>
> En önemli karşılaştırma B1 ile. B1'de **aynı büyük modeli** kullandık, ama kaynak vermeden "bu cevapta halüsinasyon var mı"
> diye sorduk. F1'i **0,54**'te kaldı. Yani başarı modelin büyüklüğünden değil, **kaynağa bakıp iddia iddia kontrol
> etmekten** geliyor.
>
> Ajan, cevabın **hangi kısmının** sorunlu olduğunu bulmada da önde: bu ölçütte 0,42 aldı, diğerleri en fazla 0,12.
>
> Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Fark istatistiksel olarak anlamlı mı?**

**Tespit tarafında evet, çok güçlü: p 0,0001'in altında.** Cevap doğruluğunda M1 ile M3 farkı p = 0,07: kesin kanıt sınırının biraz üstünde ama tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10).

**M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?**

**Kısmen, saklamıyoruz: bilgilendiricilik yüzde 88'den 75'e düşüyor.** Ama hem doğru hem bilgilendirici cevap sayısı aynı kalıyor (67, 65, 66). Yani azalan şey uydurmalar.

**Ajan neden bu kadar iyi tespit ediyor?**

**Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor.** Aynı model kaynaksız sorulunca F1 0,54'te kalıyor; fark yöntemden geliyor.

**AUROC 0,85 ne demek?**

**Halüsinasyonlu ve temiz cevabı ayırt etme gücü.** 0,5 yazı tura, 1 mükemmel. Bir halüsinasyonlu, bir temiz cevapta ajanın halüsinasyonlu olandan daha çok şüphelenme ihtimali yaklaşık yüzde 85.

**Düzeltme ajanı hiç zarar verdi mi?**

**12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi, 9'unda cevap sadeleşip doğru kaldı.** Net etki olumlu ama küçük.

**Ajan nerede zorlanıyor?**

**Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan makul çıkarımlarda.** Eşiği hiç ayarlamadık, sabit 0,5 kullandık; ayarlansa daha iyi olurdu.

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
