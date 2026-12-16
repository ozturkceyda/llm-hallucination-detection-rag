# Konuşma Metni: Kübra Nur Sülük

**Slaytların:** 5, 6, 7\
**Süre:** Slayt 5 (50 saniye), Slayt 6 (1 dakika), Slayt 7 (1 dakika)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 4 bitince **Ceyda** şunu söyleyecek: *"Bilgi kaynağımızı anlatması için sözü Kübra'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Neva**) bırakıyorsun (cümle metinde yazıyor).
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 5. Bilgi kaynağını nasıl kurduk? RAG (Kübra, ~50 saniye)

**Slaytta:** 376 sayfa → 32.734 parça → vektör → FAISS → en iyi 4 parça; altta Denver için bulunan gerçek parça.

> Teşekkürler. RAG, modele cevap vermeden önce ilgili metinleri bulup vermek demek. Açık kitap sınavı gibi.
>
> Wikipedia'dan **376 sayfa** indirdik. Her sayfayı yaklaşık 100 kelimelik parçalara böldük; toplam **32.734 parça** oldu.
>
> Her parçayı bge-small adlı bir modelle, anlamını temsil eden sayılara çevirdik. Anlamca benzer metinlerin sayıları da
> birbirine yakın oluyor. Sonra FAISS ile bu parçaları aranabilir yaptık.
>
> Bir soru geldiğinde ona **en yakın 4 parça** modele veriliyor. Altta Denver sorusu için bulunan gerçek parçayı
> görüyorsunuz: tünellerin **bavul taşımak** için olduğu yazıyor.

## Slayt 6. Üç sistem aynı soruya nasıl cevap verdi? (Kübra, ~1 dakika)

**Slaytta:** M1, M2, M3'ün Denver cevapları ve kararları; üstte "aynı model, aynı istem, sıcaklık 0".

> Aynı soruyu üç sisteme sorduk. Üçünde de **aynı model** ve aynı ayarlar var. Tek fark, modele verilen yardım.
>
> **M1** kaynaksız cevap veriyor ve **uyduruyor**: otopark ve maglev treni.
>
> **M2**'ye Wikipedia'dan 4 parça verdik. Ama soruyla tek bir arama yaptığı için doğru parçayı bulamadı ve "bilgi yok"
> dedi. Yanlış değil, ama **işe yaramıyor**.
>
> **M3**'te ajanlar kendi arama sorgularını yazdı, doğru parçayı buldu ve **hem doğru hem bilgilendirici** bir cevap verdi.
>
> Bu doğru-yanlış kararlarını ayrı bir yargıç model verdi.

## Slayt 7. M3 adım adım: gerçek bir çalışma kaydı (Kübra, ~1 dakika)

**Slaytta:** Altı adım, solda taslak cevap, "Neden silindi?" kutusu, son cevap.

> M3'ün içinde ne olduğunu gerçek bir kayıtla gösterelim.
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
>
> Doğrulama ajanının nasıl karar verdiğini anlatması için sözü Neva'ya bırakıyorum.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**RAG ile ajanlı sistemin farkı ne?**

**RAG tek adım: kaynak bul ve cevapla.** M3'te cevap yazıldıktan sonra ayrı bir ajan onu iddia iddia kontrol ediyor, kanıt eksikse tekrar araştırıyor, hata varsa düzeltiyor.

**Ajanlarınız gerçekten ajan mı?**

**Evet.** Araç kullanıyorlar (kendi arama cümlelerini yazıp arıyorlar) ve duruma göre karar veriyorlar: kabul, tekrar araştırma ya da düzeltme. Kontrollü bir akış seçtik, çünkü ölçülebilir ve tekrarlanabilir.

**Neden üç sistemde aynı model?**

**Adil karşılaştırma için.** Farklı model kullansaydık farkın ajanlardan mı modelden mi geldiğini bilemezdik.

**Neden HaluEval'i kullanmadınız?**

**Sadece cevap uzunluğuna bakan bir kural yüzde 94,5 doğruluk verdi.** Veri seti yanlı; orada yüksek skor anlamlı olmazdı.

**Hakem model güvenilir mi?**

**Üç önlem aldık: farklı model ailesi, kör puanlama ve resmî cevap anahtarı.** Ayrıca bağımsız bir ölçümle karşılaştırdık. Tespit deneyinde ise insan etiketleri var.

**Neden 100 soru? Neden Wikipedia?**

**Ücretsiz servisin günlük sınırı yüzünden 100 soru.** Wikipedia ücretsiz, geniş, bilimsel çalışmalarda standart ve TruthfulQA'nın kaynakları zaten Wikipedia.

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
