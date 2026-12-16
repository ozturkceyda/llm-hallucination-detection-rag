# Sunum Konuşma Metni

**Proje:** LLM'lerde Halüsinasyon Tespiti ve Azaltılması (RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi)\
**Ders:** YBS 4015 Yapay Zeka · **Tarih:** 17 Aralık 2026, Perşembe · **Süre:** 12 dakika, 15 slayt

---

## Bu metin nasıl kullanılır?

- Her slaytın altında **kim konuşuyor**, **kaç dakika** ve **aynen söylenecek cümleler** var.
- Cümleleri ezberlemek zorunda değilsiniz. **Kalın yazılan sayıları ve ana mesajı** mutlaka doğru söyleyin, gerisini kendi
  cümlelerinizle söyleyebilirsiniz.
- Sesli okuyunca her bölüm yazan süreye yakın çıkmalı. Uzun gelirse *italik* yazılan cümleleri atlayın (onlar isteğe bağlı).
- Sayıları söylerken virgüllü okuyun: "sıfır virgül yetmiş üç" (0,73). "Yüzde otuz iki" (%32).

## Kim ne zaman konuşuyor?

| Konuşmacı | Slaytlar | Konu | Süre |
|---|---|---|---|
| **Ceyda Öztürk** | 1, 2, 3 | Açılış, problem ve amaç, adım adım ne yaptık | ~2,3 dk |
| **Kübra Nur Sülük** | 4, 5, 6, 7, 8 | Veri setleri, bilgi kaynağı (RAG), üç sistem, doğrulama kararları, ölçüm | ~3,8 dk |
| **Neva Şahin** | 9, 10, 11 | M3'ün gerçek kaydı, Sonuç 1, Sonuç 2 | ~2,3 dk |
| **Hilal Kurt** | 12, 13, 14, 15 | Canlı demo, demo örnekleri, sonuç, kapanış | ~3 dk (Groq açıklaması demo beklemesine denk gelir) |

**Demo sırasında bilgisayarı Ceyda kullanır**, Hilal anlatır. Sorular kısmında herkes kendi bölümüyle ilgili soruları
cevaplar; kimin cevaplayacağı belli değilse Ceyda yönlendirir.

---

## Slayt 1. Başlık (Ceyda, ~20 saniye)

**Slaytta:** Proje adı, grup üyeleri, sağda "iddia bazında doğrulama" kartı (yeşil, kırmızı, gri).

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Projemizde büyük dil modellerinin uydurma bilgi üretmesini,
> yani **halüsinasyonu**, ölçtük ve azaltmaya çalıştık. Bunun için **üç sistem** kurduk ve aynı sorularla karşılaştırdık.
> Şimdi adım adım ne yaptığımızı anlatacağız.

## Slayt 2. Problem ve amacımız (Ceyda, ~1 dakika)

**Slaytta:** Halüsinasyon tanımı, Denver örneği, sağda üç araştırma sorusu (AS1, AS2, AS3).

> Halüsinasyon, modelin **doğru gibi görünen ama uydurma** bir bilgi vermesi.
>
> Soldaki örnek bizim deneyimizden. Modele "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynaksız model, yarım
> kalmış bir yeraltı otoparkı ve hiç bitirilmemiş bir maglev treni için tüneller olduğunu söyledi. Çok akıcı, çok emin ve
> **yanlış**. Gerçekte tüneller **bavul taşımak** için kullanılıyor.
>
> Model bu cevabı nereden buldu? Hiçbir yere bakmadı; **tamamen kendi hafızasından** yazdı. Bilgisi eğitimde okuduğu
> metinlerden geliyor ve belli bir tarihte donmuş durumda. Bilmediği yerde boşluğu akıcı bir uydurmayla dolduruyor.
>
> Bu yüzden üç soru sorduk. **Bir:** modele Wikipedia'dan kaynak vermek halüsinasyonu azaltır mı? **İki:** cevabı kontrol
> eden ajanlar eklemek ek fayda sağlar mı? **Üç:** doğrulama ajanımız halüsinasyonlu cevabı ne kadar iyi yakalar?

## Slayt 3. Projede adım adım ne yaptık? (Ceyda, ~1 dakika)

**Slaytta:** Beş adım ve her adımda kullanılan araçlar.

> Projeyi beş adımda yaptık.
>
> **Birinci adım:** veri setlerini inceledik ve seçtik.
>
> **İkinci adım:** Wikipedia'dan bir bilgi kaynağı kurduk. **376 sayfayı** yaklaşık 100 kelimelik **32 bin parçaya**
> böldük ve aranabilir hâle getirdik.
>
> **Üçüncü adım:** üç sistemi kodladık. Modelimiz Alibaba'nın eğittiği **Qwen**. Onu **Groq** adlı bir şirketin
> sunucularında, internet üzerinden çalıştırdık. Groq modeli eğitmiyor, sadece hızlıca çalıştırıyor; biz de soruyu bir API
> anahtarıyla gönderip cevabı geri alıyoruz.
>
> **Dördüncü adım:** deneyleri ücretsiz Google Colab'da çalıştırdık.
>
> **Beşinci adım:** sonuçları ölçtük ve birazdan göstereceğimiz Türkçe demoyu kurduk. Bütün kod ve sonuçlar GitHub'da.
>
> Veri setlerimizi anlatması için sözü Kübra'ya bırakıyorum.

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

## Slayt 12. Canlı demo (Hilal anlatır, Ceyda bilgisayarı kullanır, ~1,5 dakika)

**Slaytta:** Dört adım (Türkçe soru, ajanlar çalışır, sonuç Türkçe, M1/M2/M3 yan yana), sağda ekran görüntüsü.

**Hilal (demo başlamadan):**

> Teşekkürler. Şimdi sistemimizi canlı gösteriyoruz. Soruyu Türkçe soruyoruz. Sistem arka planda soruyu İngilizceye çeviriyor,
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

---

## Demo ters giderse ne yapılır?

| Durum | Ne yapılır | Ne söylenir |
|---|---|---|
| Cevap 1 dakikadan uzun sürüyor | Beklemeye devam edin, ajan adımlarını anlatın. 2,5 dakikayı geçerse vazgeçin. | "Ücretsiz servisin istek sınırı nedeniyle biraz bekliyoruz; bu sürede ajan adımlarını anlatayım." |
| Bağlantı açılmıyor, internet yok, "kota doldu" yazıyor | Demoyu bırakın, slayt 12'deki ekran görüntüsünü gösterin, slayt 13'e geçin. | "Canlı bağlantıda bir sorun var. Aynı sorunun gerçek çalıştırmadaki ekranı bu; sonuçlar burada görünüyor." |
| Hoca kendi sorusunu sormak istiyor | Sorun, ama Wikipedia'da olan genel bir konu olmalı. | "Tabii. Sistem İngilizce Wikipedia'da arıyor; Wikipedia'da olmayan, çok yerel bir konuda 'kanıt bulamadım' diyebilir. Bu bilerek seçtiğimiz güvenli davranış." |
| Sistem "kanıt bulamadım" diyor | Sorun değil, bunu artı olarak anlatın. | "Uydurmak yerine kaynağı olmadığını söylüyor. Kaynaksız model burada büyük ihtimalle bir şey uydururdu." |
| Bir iddia gri ya da kırmızı çıkıyor | Bunu da artı olarak anlatın. | "İşte doğrulama burada çalışıyor: kaynakta olmayan iddiayı işaretledi, kullanıcı hangi kısma güvenmemesi gerektiğini görüyor." |
| Çeviride garip bir kelime çıkıyor | Takılmayın. | "Bu otomatik çeviriden; doğrulama İngilizce metinde yapılıyor, sonucu etkilemiyor." |

## Prova planı

1. **Tek başına prova (her kişi):** Kendi bölümünüzü sesli okuyun, süre tutun. Sayıları kâğıda bakmadan söyleyebilin.
2. **Grup provası (en az 2 kez):** Baştan sona, süre tutarak. Hedef 11-12 dakika. Geçişlerde ("Sözü … bırakıyorum") durmayın.
3. **Demo provası:** Sunumdan önceki gün ve sunum sabahı, demodaki dört soruyu **aynı yazımla** bir kez çalıştırın. Böylece
   cevaplar önbelleğe girer ve sınıfta anında gelir (ayrıntı çalışma rehberinde).
4. **Soru provası:** Biriniz hoca olsun, çalışma rehberindeki sorulardan rastgele sorsun, ilgili kişi 30 saniyede cevaplasın.
