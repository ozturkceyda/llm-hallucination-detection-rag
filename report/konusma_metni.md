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
| **Ceyda Öztürk** | 1, 2, 3, 4 | Açılış, problem, araştırma soruları, literatür | ~3,2 dk |
| **Kübra Nur Sülük** | 5, 6, 7 | Üç sistem, dört ajan, veri setleri ve ölçütler | ~2,9 dk |
| **Neva Şahin** | 8, 9, 10 | Üç sonuç (doğruluk, ajan örneği, tespit) | ~2,8 dk |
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
> ve **yanlış**. Bizim sistemimiz ise kaynağa baktı ve doğru cevabı buldu: altta bagaj tünelleri var. Bunu sonuçlarda göstereceğiz.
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
> **Birinci soru:** Modele dış bir kaynak, yani Wikipedia eklemek, halüsinasyonu azaltıyor mu? Buna RAG diyoruz; birazdan
> anlatacağız.
>
> **İkinci soru:** RAG'in üstüne ajanlar eklemek ek bir fayda sağlıyor mu, bunun bedeli ne?
>
> **Üçüncü soru:** Doğrulama ajanımız halüsinasyonlu cevapları ne kadar iyi yakalıyor?
>
> İlk iki soru halüsinasyonu **azaltmakla**, üçüncüsü onu **tespit etmekle** ilgili. Bu ikisini ayrı ayrı ölçtük.

---

## Slayt 4. İlgili çalışmalar (Ceyda, ~30 saniye)

**Slaytta:** Tespit, azaltma, doğrulama ve ajanlar sütunları; altta "bizim farkımız".

> Literatürde üç ana yaklaşım var. Birincisi halüsinasyonu **tespit eden** yöntemler, örneğin SelfCheckGPT. İkincisi
> modele dış kaynak vererek halüsinasyonu **azaltan** RAG yöntemleri. Üçüncüsü de modelin kendi cevabını adım adım
> **doğruladığı** ajan yöntemleri, örneğin Chain-of-Verification.
>
> Bu çalışmaların çoğu tek bir yöntem öneriyor. **Bizim farkımız**, bu üç yaklaşımı aynı model, aynı veri ve aynı
> koşullarda yan yana koyup karşılaştırmamız.
>
> Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum.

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

---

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

---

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

---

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

---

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
> **İkinci soru:** Ajanlar ek fayda sağlıyor mu? **Evet**: yüzde 24'ten yüzde 21'e. Üstelik her iddiayı kaynağıyla
> gösterdiği için cevap **kontrol edilebilir** hâle geliyor.
>
> **Üçüncü soru:** Doğrulama ajanı ne kadar iyi? **En iyi yöntem**: F1 0,73, AUROC 0,85 ve diğer tüm yöntemlerden anlamlı
> olarak daha iyi.
>
> Kısacası: halüsinasyonu en çok **kaynak eklemek** azaltıyor; ajanlar ise her iddiayı kaynağıyla göstererek cevabı
> **güvenilir ve şeffaf** yapıyor.

---

## Slayt 14. Güçlü yönler ve sonraki adımlar (Hilal, ~30 saniye)

**Slaytta:** Solda güçlü yönler, sağda sonraki adımlar.

> Çalışmamızın güçlü yönleri: üç mimariyi aynı koşullarda adil karşılaştırdık, insan etiketli veride istatistiksel olarak
> anlamlı bir üstünlük gösterdik, sistemimiz her iddiayı kaynağıyla gösteriyor ve Türkçe soru alan çalışan bir demomuz var.
>
> Sonraki adımda sistemi daha büyük bir soru kümesiyle, insan puanlayıcılarla, haber ve akademik kaynaklarla ve Türkçe
> bir veri setiyle genişletmek istiyoruz.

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
