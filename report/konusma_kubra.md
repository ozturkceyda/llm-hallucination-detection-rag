# Konuşma Metni: Kübra Nur Sülük

**Slaytların:** 4, 5, 6, 7, 8\
**Süre:** Slayt 4 (45 saniye), Slayt 5 (50 saniye), Slayt 6 (1 dakika), Slayt 7 (50 saniye), Slayt 8 (1 dakika)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 3 bitince **Ceyda** şunu söyleyecek: *"Veri setlerimizi anlatması için sözü Kübra'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Neva**) bırakıyorsun (cümle metinde yazıyor).
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 4. Kullandığımız veri setleri (Kübra, ~45 saniye)

**Slaytta:** TruthfulQA, RAGTruth, altta "HaluEval neden elendi? %94,5".

> Teşekkürler. İki veri seti kullandık.
>
> **TruthfulQA**, insanların sık yanıldığı tuzaklı sorulardan oluşuyor; her sorunun doğru cevabı var. Kaynağı Wikipedia
> olan 474 sorudan **100 soru** seçtik ve sistemlerin cevap doğruluğunu ölçtük.
>
> **RAGTruth**'ta ise modellerin yazdığı cevaplardaki uydurma kısımları **insanlar tek tek işaretlemiş**. Bunu halüsinasyonu
> ne kadar iyi yakaladığımızı ölçmek için kullandık. 150 cevabın **48'i** halüsinasyonlu.
>
> HaluEval'i de inceledik. Ama sadece "uzun cevap halüsinasyondur" diyen tek satırlık bir kural bile **yüzde 94,5** doğru
> tahmin etti. Yani veri setinde bir kısayol var; bu yüzden onu kullanmadık.

## Slayt 5. Bilgi kaynağını nasıl kurduk? RAG (Kübra, ~50 saniye)

**Slaytta:** 376 sayfa → 32.734 parça → vektör → FAISS → en iyi 4 parça; altta Denver için bulunan gerçek parça.

> RAG, modele cevap vermeden önce ilgili metinleri bulup vermek demek. Açık kitap sınavı gibi.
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

## Slayt 7. Doğrulama ajanı nasıl karar veriyor? (Kübra, ~50 saniye)

**Slaytta:** Denver taslağının 4 iddiası ve kararları; sağda üç karar türü ve RAGTruth'tan "Wardi" örneği.

> Doğrulama ajanı cevabı küçük iddialara bölüyor ve her birini kaynakla karşılaştırıyor.
>
> Her iddia üç karardan birini alıyor: **destekli**, **çelişiyor** ya da **kanıt yok**.
>
> Solda Denver taslağının dört iddiası var; bu örneğin tamamını birazdan Neva anlatacak. Kuralımız basit: **tek bir iddia bile çelişiyor ya da kanıtsızsa, cevap
> halüsinasyonlu sayılıyor.** Güvenilirlik skoru da buna göre hesaplanıyor.
>
> Sağda RAGTruth'tan bir örnek. Cevap "Wardi'nin görünüşü hakkında çok az şey biliniyor" diyor. Ama kaynak onun boyunu,
> saçını, gözlerini veriyor. Ajan bunu **çelişki** olarak yakaladı.

## Slayt 8. Başarıyı nasıl ölçtük? (Kübra, ~1 dakika)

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
