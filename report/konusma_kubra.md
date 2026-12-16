# Konuşma Metni: Kübra Nur Sülük

**Slaytların:** 5, 6, 7\
**Süre:** Slayt 5 (1 dakika), Slayt 6 (1 dakika), Slayt 7 (1 dakika 15 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 4 bitince **Ceyda** şunu söyleyecek: *"Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Neva**) bırakıyorsun (cümle metinde yazıyor).
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 5. Karşılaştırdığımız üç sistem: aynı soruya üç cevap (Kübra, ~1 dakika)

**Slaytta:** M1, M2, M3'ün Denver sorusuna gerçek cevapları ve kararları; üstte "aynı model qwen3.8-27b, aynı istem, sıcaklık 0".

> Teşekkürler. Aynı Denver sorusunu üç sisteme sorduk. Üçünde de **aynı model**, Groq üzerinden çalışan qwen3.8-27b, aynı
> talimat ve aynı ayarlar var. Tek fark, modele verilen yardım.
>
> **M1**'e soru doğrudan soruluyor, kaynak yok. Cevabı: yarım kalmış otopark ve maglev treni. **Uydurma.**
>
> **M2**'de Wikipedia'da bir kez arama yapılıyor ve en yakın 4 parça modele veriliyor. Ama tek aramada doğru parça
> gelmedi; model "kaynaklarda bilgi yok" dedi. **Yanlış değil ama işe yaramıyor.**
>
> **M3**'te ajanlar kendi arama sorgularını yazıyor, cevabı iddia iddia kontrol ediyor ve gerekirse düzeltiyor. Cevabı:
> tüneller bavul taşımak için; sığınak ya da uzaylı yuvası iddiaları komplo teorisi. **Hem doğru hem bilgilendirici.**
>
> Bu kararları ayrı bir yargıç model verdi.

## Slayt 6. M3: dört ajan nasıl birlikte çalışıyor? (Kübra, ~1 dakika)

**Slaytta:** Dört ajanın akışı ve rolleri; altta Denver taslağının 4 iddiası ve kararları.

> M3'te dört ajan var.
>
> **Araştırma ajanı** arama sorgusu yazıp Wikipedia'dan parça getiriyor. **Cevap ajanı** bu parçalara bakarak taslak
> yazıyor. **Doğrulama ajanı** taslağı küçük iddialara bölüp her birini kaynakla karşılaştırıyor: destekli, çelişiyor ya
> da kanıt yok. **Düzeltme ajanı** da sorunlu kısmı cevaptan çıkarıyor.
>
> Hepsi destekliyse cevap kabul ediliyor. Kanıt eksikse sistem bir tur daha araştırıyor.
>
> Altta gerçek bir örnek var. Denver taslağındaki **4 iddiadan 3'ü** kaynakla destekli. Ama "havalimanı yönetimi bunu
> açıkladı" iddiasının kaynakta **kanıtı yok**.
>
> Kuralımız basit: **tek bir sorunlu iddia bile cevabı halüsinasyonlu yapar** ve güvenilirlik skorunu düşürür. Bu örneğin
> devamını Neva bulgularda anlatacak.

## Slayt 7. Veri setleri, bilgi kaynağı ve metrikler (Kübra, ~1 dakika 15 saniye)

**Slaytta:** Solda TruthfulQA, RAGTruth, Wikipedia kaynağı, HaluEval notu; sağda ölçütler ve hesapları.

> Solda kullandığımız veriler var.
>
> **TruthfulQA**'dan 100 tuzaklı soru seçtik; sistemlerin cevap doğruluğunu bununla ölçtük. **RAGTruth**'ta uydurma
> kısımları insanlar işaretlemiş; 150 cevabın **48'i** halüsinasyonlu. Tespit başarısını bununla ölçtük.
>
> Bilgi kaynağımız **Wikipedia**: **376 sayfayı** yaklaşık 100 kelimelik **32.734 parçaya** böldük, her parçayı anlamını
> taşıyan sayılara çevirdik ve her soruya **en yakın 4 parçayı** modele verdik.
>
> HaluEval'i kullanmadık, çünkü "uzun cevap halüsinasyondur" diyen basit bir kural bile **yüzde 94,5** doğru tahmin etti.
>
> Sağda ölçtüklerimiz ve hesapları var. Örneğin ajanımız 48 halüsinasyonlu cevabın **43'ünü** yakaladı: **recall 0,90**.
> Verdiği 70 alarmın 43'ü doğruydu: **precision 0,61**. İkisinin dengesi **F1, 0,73**.
>
> Sonuçları anlatması için sözü Neva'ya bırakıyorum.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**AUROC 0,85 ne demek?**

**Halüsinasyonlu ve temiz cevabı ayırt etme gücü.** 0,5 yazı tura, 1 mükemmel. Bir halüsinasyonlu, bir temiz cevapta ajanın halüsinasyonlu olandan daha çok şüphelenme ihtimali yaklaşık yüzde 85.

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
