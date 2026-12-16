# Konuşma Metni: Neva Şahin

**Slaytların:** 8, 9, 10\
**Süre:** Slayt 8 (50 saniye), Slayt 9 (1 dakika), Slayt 10 (1 dakika)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 7 bitince **Kübra** şunu söyleyecek: *"Doğrulama ajanının nasıl karar verdiğini anlatması için sözü Neva'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Hilal**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Sayıları yavaş ve net söyle. Sınıf en çok senin bölümündeki sayıları hatırlayacak.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 8. Doğrulama ajanı nasıl karar veriyor? (Neva, ~50 saniye)

**Slaytta:** Denver taslağının 4 iddiası ve kararları; sağda üç karar türü ve RAGTruth'tan "Wardi" örneği.

> Teşekkürler. Doğrulama ajanı cevabı küçük iddialara bölüyor ve her birini kaynakla karşılaştırıyor.
>
> Her iddia üç karardan birini alıyor: **destekli**, **çelişiyor** ya da **kanıt yok**.
>
> Solda Denver taslağının dört iddiası var. Kuralımız basit: **tek bir iddia bile çelişiyor ya da kanıtsızsa, cevap
> halüsinasyonlu sayılıyor.** Güvenilirlik skoru da buna göre hesaplanıyor.
>
> Sağda RAGTruth'tan bir örnek. Cevap "Wardi'nin görünüşü hakkında çok az şey biliniyor" diyor. Ama kaynak onun boyunu,
> saçını, gözlerini veriyor. Ajan bunu **çelişki** olarak yakaladı.

## Slayt 9. Başarıyı nasıl ölçtük? (Neva, ~1 dakika)

**Slaytta:** Solda TruthfulQA ölçümü ve yargıcın Denver kararı, sağda recall, precision, F1, AUROC hesapları.

> İki deneyi farklı ölçtük.
>
> **TruthfulQA**'da 300 cevabı ayrı bir **yargıç model** okudu ve doğru cevapla karşılaştırdı. Hangi sistemin cevabı
> olduğunu bilmiyordu. Doğruluk, 100 sorudan kaçının doğru cevaplandığı. Halüsinasyon oranı da yanlış olanların oranı.
>
> **RAGTruth**'ta ise ajanın kararını insan etiketiyle karşılaştırdık.
>
> Ajanımız 48 halüsinasyonlu cevabın **43'ünü** yakaladı: bu **recall 0,90**. Verdiği 70 alarmın 43'ü doğruydu: bu
> **precision 0,61**. İkisinin dengesi **F1, 0,73**.
>
> AUROC'ta 0,5 yazı-tura demek, 1 mükemmel demek. Bizimki **0,85**.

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
>
> İkinci sonucu anlatması için sözü Hilal'e bırakıyorum.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Fark istatistiksel olarak anlamlı mı?**

**Tespit tarafında evet, çok güçlü: p 0,0001'in altında.** Cevap doğruluğunda M1 ile M3 farkı p = 0,07: kesin kanıt sınırının biraz üstünde ama tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10).

**M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?**

**Kısmen, saklamıyoruz: bilgilendiricilik yüzde 88'den 75'e düşüyor.** Ama hem doğru hem bilgilendirici cevap sayısı aynı kalıyor (67, 65, 66). Yani azalan şey uydurmalar.

**AUROC 0,85 ne demek?**

**Halüsinasyonlu ve temiz cevabı ayırt etme gücü.** 0,5 yazı tura, 1 mükemmel. Bir halüsinasyonlu, bir temiz cevapta ajanın halüsinasyonlu olandan daha çok şüphelenme ihtimali yaklaşık yüzde 85.

**Düzeltme ajanı hiç zarar verdi mi?**

**12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi, 9'unda cevap sadeleşip doğru kaldı.** Net etki olumlu ama küçük.

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
