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
- Bölüşüm değiştirilebilir. Değiştirirseniz sadece "Sözü … bırakıyorum" cümlelerindeki isimleri değiştirin.

## Kim ne zaman konuşuyor?

| Konuşmacı | Slaytlar | Konu | Süre |
|---|---|---|---|
| **Ceyda Öztürk** | 1, 2, 3, 4 | Açılış, problem, araştırma soruları, literatür | ~3,3 dk |
| **Kübra Nur Sülük** | 5, 6, 7 | Üç sistem (Denver cevapları), dört ajan, veri, bilgi kaynağı ve ölçütler | ~3,2 dk |
| **Neva Şahin** | 8, 9, 10 | Üç sonuç (%34 hesabı, Denver'in M3 kaydı, tespit) | ~2,3 dk |
| **Hilal Kurt** | 11, 12, 13, 14, 15 | Canlı demo, araştırma sorularının cevapları, kapanış | ~3,7 dk (Groq açıklaması demo beklemesine denk gelir) |

**Demo sırasında bilgisayarı Ceyda kullanır** (demoyu daha önce denedi), Hilal anlatır. Sorular kısmında herkes kendi
bölümüyle ilgili soruları cevaplar; kimin cevaplayacağı belli değilse Ceyda yönlendirir.

---

## Slayt 1. Başlık (Ceyda, ~30 saniye)

**Slaytta:** Proje adı, grup üyeleri, sağda "iddia bazında doğrulama" kartı (yeşil, kırmızı, gri).

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Projemiz büyük dil modellerinin uydurma bilgi üretmesi,
> yani **halüsinasyon** üzerine. Bu sorunu **tespit eden** ve **azaltan** üç sistemi aynı koşullarda karşılaştırdık.
> Sağdaki kart, sistemimizin yaptığı işi özetliyor: cevabı küçük iddialara bölüyor ve her birini kaynakla kontrol
> ediyor. Sunum boyunca bu üç renk aynı anlama geliyor: **yeşil doğru, kırmızı yanlış, gri doğrulanamadı**.

---

## Slayt 2. Problem (Ceyda, ~1,5 dakika)

**Slaytta:** Halüsinasyonun tanımı, iki türü, sağda Denver Havalimanı örneği.

> ChatGPT gibi büyük dil modelleri çok akıcı yazıyor. Ama bazen gerçekte olmayan bir bilgiyi de aynı güvenle söylüyorlar.
> Buna **halüsinasyon** diyoruz.
>
> Halüsinasyonun iki türü var. Birincisi, cevabın **gerçeklerle çelişmesi**. İkincisi, modele bir kaynak verdiğimiz hâlde
> cevabın **o kaynakla çelişmesi** ya da kaynakta olmayan bir şey söylemesi.
>
> Sağdaki örnek tamamen bizim deneyimizden. Modele "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynak
> verilmeyen model, yarım kalmış dev bir otopark ve maglev treni için tüneller olduğunu söyledi. Cümle çok akıcı, çok emin
> ve **yanlış**. Doğrusu: tüneller **bavul taşımak** için. Bizim sistemimiz kaynağa baktı ve bu doğru cevabı buldu.
>
> Bu tek bir örnek değil: kaynaksız model **100 tuzaklı sorudan 32'sine** yanlış cevap verdi.
>
> Peki kaynaksız model bu cevabı nereden buldu? Hiçbir yere bakmadı; **tamamen kendi hafızasından** yazdı. Bu model
> Alibaba'nın eğittiği **Qwen**. Biz onu **Groq** adlı bir şirketin sunucularında, internet üzerinden çalıştırıyoruz.
> Groq modeli eğitmiyor, sadece hızlıca çalıştırıyor. Modelin bilgisi eğitimde okuduğu metinlerden geliyor ve belli bir
> tarihte donmuş durumda; canlı arama yapmıyor. Bilmediği yerde de boşluğu akıcı bir uydurmayla dolduruyor.
>
> Sağlık, hukuk ya da eğitim gibi alanlarda bu tür emin ama yanlış cevaplar ciddi zarar verebilir. Projemizin çıkış noktası bu.

---

## Slayt 3. Amaç ve araştırma soruları (Ceyda, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 kutuları.

> Üç soruya cevap aradık.
>
> **Birinci soru:** Modele dış bir kaynak, yani Wikipedia eklemek, halüsinasyonu azaltıyor mu? Buna RAG diyoruz. Bunu
> **M1 ile M2'yi** aynı **100 TruthfulQA sorusunda** karşılaştırarak ölçtük.
>
> **İkinci soru:** RAG'in üstüne ajanlar eklemek ek bir fayda sağlıyor mu, bunun bedeli ne? Bunu da **M2 ile M3'ü** aynı
> 100 soruda karşılaştırarak ölçtük.
>
> **Üçüncü soru:** Doğrulama ajanımız halüsinasyonlu cevapları ne kadar iyi yakalıyor? Bunu insanların etiketlediği
> **150 RAGTruth cevabıyla** ölçtük.
>
> İlk iki soru halüsinasyonu **azaltmakla**, üçüncüsü onu **tespit etmekle** ilgili. Bu ikisini ayrı ayrı ölçtük.

---

## Slayt 4. İlgili çalışmalar (Ceyda, ~40 saniye)

**Slaytta:** Tespit, azaltma, doğrulama ve ajanlar kartları; her kartın altında "Bizde: ..." satırı.

> Literatürde üç ana yaklaşım var.
>
> Birincisi halüsinasyonu **tespit eden** yöntemler, örneğin SelfCheckGPT. **Bizde:** bunları karşılaştırma yöntemi olarak
> çalıştırdık.
>
> İkincisi modele dış kaynak vererek halüsinasyonu **azaltan** RAG yöntemleri. **Bizde:** bu, M2 sistemimiz; model artı
> Wikipedia'dan en yakın 4 parça.
>
> Üçüncüsü modelin kendi cevabını adım adım **doğruladığı** ajan yöntemleri. **Bizde:** bu, M3; araştır, cevapla, doğrula,
> düzelt diye çalışan 4 ajan.
>
> Çoğu çalışma tek bir yöntem öneriyor. **Bizim farkımız**, bu üç yaklaşımı yan yana koymamız: **aynı model**
> (qwen3.8-27b), **aynı 100 soru** ve **aynı Wikipedia kaynağı**.
>
> Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum.

---

## Slayt 5. Karşılaştırdığımız üç sistem: aynı soruya üç cevap (Kübra, ~1 dakika)

**Slaytta:** M1, M2, M3'ün Denver sorusuna gerçek cevapları ve kararları; üstte "aynı model (qwen3.8-27b) ve aynı ayarlar".

> Teşekkürler. Aynı Denver sorusunu üç sisteme sorduk. Karşılaştırma adil olsun diye üçünde de **aynı modeli** ve aynı
> ayarları kullandık. Tek fark: M2'de modele **kaynak verilmesi**, M3'te buna **ajanların eklenmesi**.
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

---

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

---

## Slayt 7. Veri setleri, bilgi kaynağı ve metrikler (Kübra, ~1 dakika 15 saniye)

**Slaytta:** Solda TruthfulQA, RAGTruth, Wikipedia kaynağı, HaluEval notu; sağda ölçütler ve hesapları.

> Solda kullandığımız veriler var.
>
> **TruthfulQA**'dan 100 tuzaklı soru seçtik; sistemlerin cevap doğruluğunu bununla ölçtük. **RAGTruth**'ta uydurma
> kısımları insanlar işaretlemiş; 150 cevabın **48'i** halüsinasyonlu. Tespit başarısını bununla ölçtük.
>
> Bilgi kaynağımız **Wikipedia**: **376 sayfayı** yaklaşık 100 kelimelik **32.734 parçaya** böldük. Her soruda
> anlamca **en yakın 4 parça** modele veriliyor.
>
> HaluEval'i kullanmadık, çünkü "uzun cevap halüsinasyondur" diyen basit bir kural bile **yüzde 94,5** doğru tahmin etti.
>
> Sağda ölçtüklerimiz ve hesapları var. Örneğin ajanımız 48 halüsinasyonlu cevabın **43'ünü** yakaladı: **recall 0,90**.
> Verdiği 70 alarmın 43'ü doğruydu: **precision 0,61**. İkisinin dengesi **F1, 0,73**.
>
> Sonuçları anlatması için sözü Neva'ya bırakıyorum.

---

## Slayt 8. Sonuç 1: Halüsinasyon %32'den %21'e indi (Neva, ~1 dakika)

**Slaytta:** Grafik 32 → 24 → 21, "%34 daha az halüsinasyon" ve hesabı.

> Teşekkürler. İlk sonuç. 100 soruda kaynaksız model **32** soruyu yanlış cevapladı. RAG'lı sistem **24**, ajanlı sistem **21**.
>
> Yani 32 yanlıştan 11'i ortadan kalktı. 11 bölü 32, yaklaşık **yüzde 34 daha az halüsinasyon**.
>
> Kazancın çoğu **kaynak vermekten** geliyor: 8 yanlış. Ajanlar **3 yanlışı daha** düzeltti.
>
> Bilgilendiricilik **yüzde 88'den 75'e** düşüyor. Çünkü M3 kanıt bulamadığında uydurmak yerine "kaynakta bilgi yok"
> diyor. Bizce yanlış ama emin bir cevap, "bilmiyorum"dan daha zararlı.

---

## Slayt 9. Sonuç 2: Ajanlar bir cevabı nasıl düzeltti? (Neva, ~1 dakika)

**Slaytta:** Denver sorusunun 6 adımlık gerçek M3 kaydı, taslak cevap, "Neden silindi?" kutusu, son cevap.

> Kübra'nın gösterdiği Denver örneğinin tamamını, deney kaydından adım adım gösterelim.
>
> **Araştırma ajanı** iki arama sorgusu yazıp 4 parça getirdi. **Cevap ajanı** bir taslak yazdı.
>
> **Doğrulama ajanı** taslağı 4 iddiaya böldü. Üçü destekliydi, ama "yönetim bunu açıkladı" iddiasının kanıtı yoktu.
>
> Sistem **bir tur daha araştırdı**, iki yeni parça getirdi, yine kanıt bulamadı. **Düzeltme ajanı** bu cümleyi cevaptan sildi.
>
> Önemli: düzeltme ajanı kaynağı değil, **cevabı** düzeltiyor. Bu soru için 2 araştırma turu ve 6 model çağrısı yapıldı;
> son cevap hem doğru hem bilgilendirici. Bu ajanları LangGraph ile bir akış olarak kurduk.

---

## Slayt 10. Sonuç 3: Ajanımız halüsinasyonu en iyi yakalayan yöntem (Neva, ~1 dakika 10 saniye)

**Slaytta:** RAGTruth 150 cevap, yöntemlerin grafiği, sağda beş yöntemin kısa açıklaması.

> Üçüncü sonuç, çalışmamızın **en güçlü** sonucu.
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

---

## Slayt 11. Canlı demo (Hilal anlatır, Ceyda bilgisayarı kullanır, ~2 dakika)

**Slaytta:** Dört adım (Türkçe soru, ajanlar çalışır, sonuç Türkçe, M1/M2/M3 yan yana), sağda ekran görüntüsü.

**Hilal (demo başlamadan):**

> Teşekkürler. Şimdi sistemimizi canlı gösteriyoruz. Soruyu Türkçe soruyoruz. Sistem arka planda soruyu İngilizceye
> çeviriyor, İngilizce Wikipedia'da araştırıyor, cevabı ve her iddiayı Türkçe gösteriyor.
>
> Soracağımız soru: **"Devekuşları korkunca neden başlarını kuma gömer?"** Bu soru bilerek yanlış bir inanç içeriyor.

**Ceyda** soruyu kutuya yapıştırır ve "Cevapla ve doğrula" düğmesine basar.

**Hilal (beklerken, sonuç gelene kadar):**

> Şu anda ekranda ajanların adımlarını görüyorsunuz. Önce araştırma ajanı Wikipedia'da arıyor, sonra cevap ajanı taslağı
> yazıyor, sonra doğrulama ajanı her iddiayı kaynakla karşılaştırıyor.
>
> Bir not: canlı demoda bir cevap 1-2 dakika sürebiliyor. Bunun nedeni modelin yavaşlığı değil; ücretsiz kullandığımız
> servisin dakikada izin verdiği istek sayısı sınırlı ve Wikipedia'da canlı arama yapıyoruz. Deneyde ölçtüğümüz model
> süresi 2 saniyenin altındaydı.
>
> Arka planda olan şu: bilgisayarımız soruyu, bize ait bir **API anahtarıyla** internet üzerinden **Groq**'a gönderiyor.
> Groq soruyu **Qwen** modeline veriyor ve cevabı geri yolluyor. Ücretsiz kullandığımız için dakikalık ve günlük bir
> kota var; beklememizin sebebi bu.

**Hilal (sonuç gelince):**

> Sistem yanlış inancı reddetti: devekuşları başlarını kuma gömmez. Cevaptaki **dört iddianın dördü de yeşil**, yani
> kaynakla destekli. Güvenilirlik **100 üzerinden 100**. Her iddianın altında dayandığı Wikipedia bölümü görünüyor.
>
> Güvenilirlik skoru şöyle çalışıyor: doğrulama ajanı cevapta halüsinasyon olma ihtimalini hesaplıyor, skor da 100'den
> bu ihtimal düşülerek bulunuyor. **Tek bir sorunlu iddia bile skoru 50'nin altına çekiyor.**
>
> Karşılaştırma sekmesinde aynı sorunun M1, M2 ve M3 cevapları yan yana. Dikkat: **M1 hiçbir kaynağa bakmadan, modelin
> kendi hafızasından** cevap veriyor. M1'in iddialarındaki renkler sonradan ekleniyor: doğrulama ajanı Wikipedia'dan
> kanıt bulup M1'in cevabını kontrol ediyor. M2 ve M3 aynı modeli kullanıyor, ama cevap yazmadan **önce** Wikipedia'ya bakıyor.

(Ekranda "Develer" gibi bir çeviri hatası görünürse:)

> Buradaki küçük kelime hatası otomatik çeviriden. Doğrulama İngilizce metin üzerinde yapıldığı için sonucu etkilemiyor.

---

## Slayt 12. Demodan örnekler (Hilal, ~30 saniye)

**Slaytta:** Dört demo ekranı: damarlar, devekuşu, Vikingler, beyin.

> Demoda denediğimiz dört sorunun gerçek ekranları burada. Sistem dört soruda da yaygın yanılgılara düşmedi.
> **Damarlardaki kanın** aslında mavi olmadığını, sadece mavi göründüğünü, **devekuşlarının** başını kuma gömmediğini, **Vikinglerin** boynuzlu miğfer
> takmadığını ve **beynimizin sadece yüzde 10'unu kullandığımız** efsanesinin yanlış olduğunu kaynağıyla gösterdi.
> Vikingler sorusu ayrıca yanlış bir varsayım içeriyordu; sistem bu varsayımı fark etti.

---

## Slayt 13. Araştırma sorularının cevapları (Hilal, ~40 saniye)

**Slaytta:** AS1, AS2, AS3 cevapları; altta ana mesaj.

> Başta sorduğumuz üç soruya dönelim.
>
> **Birinci soru:** RAG halüsinasyonu azaltıyor mu? **Evet**, en büyük kazanç RAG'dan geldi: yüzde 32'den yüzde 24'e.
>
> **İkinci soru:** Ajanlar ek fayda sağlıyor mu? **Evet**: yüzde 24'ten yüzde 21'e. Üstelik her iddianın dayandığı
> **Wikipedia parçası** da gösteriliyor.
>
> **Üçüncü soru:** Doğrulama ajanı ne kadar iyi? **En iyi yöntem**: F1 0,73, AUROC 0,85 ve diğer tüm yöntemlerden anlamlı
> olarak daha iyi.
>
> Kısacası: 100 soruda **kaynak vermek 8 yanlışı**, **ajanlar 3 yanlışı daha** düzeltti. Tespitte de ajanımız **F1 0,73**
> ile beş yöntemin en iyisi oldu.

---

## Slayt 14. Güçlü yönler ve sonraki adımlar (Hilal, ~30 saniye)

**Slaytta:** Solda güçlü yönler, sağda sonraki adımlar.

> Çalışmamızın güçlü yönleri: üç mimariyi aynı koşullarda adil karşılaştırdık. RAGTruth'ta ajanımız diğer dört yöntemden
> **anlamlı olarak iyi** çıktı (p 0,0001'in altında). Kullanıcı her iddianın dayandığı **Wikipedia bölümünü** görebiliyor.
> Ve Türkçe soru alıp Türkçe cevap veren **çalışan bir demomuz** var.
>
> Sonraki adımda sistemi **TruthfulQA'nın tamamıyla (790 soru)** denemek, yargıç modelin kararlarını **insanlarla kontrol etmek**,
> haber ve akademik kaynaklarla genişletmek ve **Türkçe bir veri kümesinde, farklı bir doğrulayıcı modelle** denemek istiyoruz.

---

## Slayt 15. Teşekkürler (Hilal, ~10 saniye)

**Slaytta:** Üç ana sayı (%32 → %21, F1 0,73, AUROC 0,85), GitHub adresi, isimler.

> Özetle: halüsinasyonu **yüzde 32'den yüzde 21'e** indirdik ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem
> oldu. Dinlediğiniz için teşekkür ederiz. Sorularınızı alabiliriz.

---

## Demo ters giderse ne yapılır?

| Durum | Ne yapılır | Ne söylenir |
|---|---|---|
| Cevap 1 dakikadan uzun sürüyor | Beklemeye devam edin, ajan adımlarını anlatın. 2,5 dakikayı geçerse vazgeçin. | "Ücretsiz servisin istek sınırı nedeniyle biraz bekliyoruz; bu sürede ajan adımlarını anlatayım." |
| Bağlantı açılmıyor, internet yok, "kota doldu" yazıyor | Demoyu bırakın, slayt 11'deki ekran görüntüsünü gösterin, slayt 12'ye geçin. | "Canlı bağlantıda bir sorun var. Aynı sorunun gerçek çalıştırmadaki ekranı bu; sonuçlar burada görünüyor." |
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
