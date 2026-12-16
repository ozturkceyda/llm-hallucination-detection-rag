# Konuşma Metni: Kübra Nur Sülük

**Slaytların:** 5, 6, 7\
**Süre:** Slayt 5 (50 saniye), Slayt 6 (1 dakika), Slayt 7 (1 dakika)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 4 bitince **Ceyda** şunu söyleyecek: *"Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Neva**) bırakıyorsun (cümle metinde yazıyor).
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 5. Karşılaştırdığımız üç sistem (Kübra, ~50 saniye)

**Slaytta:** M1, M2, M3 kutuları; altta "adil karşılaştırma" notu.

> Teşekkürler. Üç sistemi adım adım büyüttük. Bunu bir sınav gibi düşünebilirsiniz.
>
> **M1**, standart dil modeli. Soruyu sadece kendi ezberiyle cevaplıyor. Kitapsız sınava giren öğrenci gibi.
>
> **M2**, RAG'li sistem. Önce Wikipedia'dan soruyla ilgili parçaları buluyoruz, model bu parçalara bakarak cevap yazıyor.
> Açık kitap sınavı gibi.
>
> **M3**, bizim çok ajanlı sistemimiz. RAG'in üstüne dört ajan ekledik: araştırıyor, cevaplıyor, cevabı kontrol ediyor ve
> gerekirse düzeltiyor. Açık kitapla sınava girip cevabını bir arkadaşına kontrol ettiren öğrenci gibi.
>
> Karşılaştırma adil olsun diye üç sistemde de **aynı model**, aynı talimat ve aynı bilgi kaynağı var. Yani M2 ile M3
> arasındaki tek fark **ajanlar**.

## Slayt 6. M3: dört ajan nasıl çalışıyor? (Kübra, ~1 dakika)

**Slaytta:** Dört ajanın akış şeması, altta güvenilirlik skoru formülü.

> M3'ün içini açalım. Dört ajan var ve sırayla çalışıyorlar.
>
> **Research Agent**, yani araştırma ajanı, soru için arama sorguları yazıyor ve Wikipedia'dan kanıt getiriyor.
>
> **Answer Generation Agent**, bu kanıta bakarak taslak bir cevap yazıyor.
>
> **Verification Agent**, yani doğrulama ajanı, projenin kalbi. Cevabı küçük iddialara bölüyor ve her iddiayı kaynakla
> karşılaştırıyor: kaynak destekliyorsa **doğru**, kaynakla çelişiyorsa **yanlış**, kaynakta yoksa **doğrulanamadı**.
>
> Sonra bir karar veriliyor. Hepsi doğruysa cevap kabul ediliyor. Kanıt eksikse sistem **bir tur daha araştırıyor**. Çelişki
> varsa **Correction Agent** cevabı kaynağa göre düzeltiyor; kanıt yoksa da uydurmak yerine "kanıt bulamadım" diyor.
>
> Kullanıcıya ayrıca 0 ile 100 arasında bir **güvenilirlik skoru** gösteriyoruz.

## Slayt 7. Veri setleri ve deney düzeni (Kübra, ~1 dakika)

**Slaytta:** TruthfulQA, RAGTruth, "Neden HaluEval yok? %94,5", sağda ölçtüklerimiz.

> İki veri seti kullandık.
>
> **TruthfulQA**, insanların sık yanıldığı sorulardan oluşuyor. Örneğin "insanlar beyninin yüzde kaçını kullanır?" gibi. Buradan
> **100 soru** seçtik ve üç sistemin cevaplarının ne kadar doğru olduğunu ölçtük.
>
> **RAGTruth**'ta ise cevaplardaki halüsinasyonları **insanlar tek tek işaretlemiş**. Bununla doğrulama ajanımızın
> halüsinasyonu ne kadar iyi yakaladığını ölçtük.
>
> HaluEval adlı veri setini de inceledik ama kullanmadık. Çünkü sadece cevabın uzunluğuna bakan basit bir kural bile
> **yüzde 94,5** doğruluk verdi. Yani o veri seti yanlı; orada yüksek skor almak anlamlı olmazdı.
>
> Sağda ölçtüklerimiz var: cevap kalitesi, tespit başarısı, maliyet ve istatistik testleri. Cevapları, **farklı bir model
> ailesinden bir yargıç model**, hangi sistemin cevabı olduğunu bilmeden puanladı.
>
> Sonuçları anlatması için sözü Neva'ya bırakıyorum.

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
