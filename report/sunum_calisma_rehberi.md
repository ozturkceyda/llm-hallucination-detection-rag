# Sunuma Hazırlık Rehberi: Projemizi Baştan Sona Anlamak

**Kimin için:** Grubumuzun dört üyesi (Ceyda, Kübra, Neva, Hilal).\
**Amaç:** Projeyi hiç bilmeyen birine anlatır gibi, en basit hâliyle baştan sona anlamak. Sunumda ve hocanın sorularında
rahat konuşabilmek.\
**Nasıl okunur:** Sırayla okuyun. Her bölüm bir öncekinin üstüne kurulu. Teknik kelimelerin İngilizcesi parantez içinde,
çünkü hoca bu kelimelerle soru sorabilir. En sondaki **"Ezber kartı"** sunum sabahı tekrar için.

---

## İçindekiler

1. Projemiz 30 saniyede (ezberleyin)
2. Temel kavramlar, en basit hâliyle
3. Projeyi adım adım ne yaptık? (hikâye)
4. Üç sistem: M1, M2, M3
5. M3'ün içi: dört ajan bir soruyu nasıl cevaplıyor?
6. İki deney ve iki veri seti
7. Tespit yöntemleri (B0, B1, B2, NLI, ajan)
8. Ölçütler (metrikler) günlük örneklerle
9. İstatistik: p değeri, McNemar, güven aralığı
10. Sonuçlarımız: her sayı ne demek?
11. Zayıf noktalarımız ve nasıl savunuruz
12. Hocanın sorabileceği sorular ve kısa cevaplar
13. Demo rehberi: önce, sırasında, ters giderse
14. Sunum günü genel tavsiyeler
15. Ezber kartı: en önemli sayılar
16. Küçük sözlük

---

## 1. Projemiz 30 saniyede (ezberleyin)

Herkes bu paragrafı kendi cümleleriyle söyleyebilmeli. Hoca "projenizi kısaca anlatın" derse bu söylenir:

> ChatGPT gibi büyük dil modelleri bazen yanlış bilgiyi çok emin bir şekilde söylüyor. Buna halüsinasyon deniyor. Biz üç
> sistemi aynı koşullarda karşılaştırdık: sadece model (M1), Wikipedia'dan kaynak bulup modele veren sistem (M2) ve bunun
> üstüne dört ajanın araştırıp, cevaplayıp, her iddiayı kaynakla kontrol edip, gerekirse düzelttiği sistem (M3). 100
> soruda halüsinasyon oranı %32'den %21'e indi. İnsanların etiketlediği veride ise doğrulama ajanımız halüsinasyonu en iyi
> yakalayan yöntem oldu (F1 0,73) ve bu fark istatistiksel olarak anlamlı. Türkçe soru sorulabilen çalışan bir demomuz da var.

Üç ana mesaj:

1. **Kaynak eklemek (RAG) halüsinasyonu en çok azaltan adım.**
2. **Ajanlar biraz daha azaltıyor ve en önemlisi her iddiayı kaynağıyla gösteriyor:** cevap kontrol edilebilir oluyor.
3. **Kaynağa bakarak iddia iddia kontrol etmek, halüsinasyonu yakalamanın en iyi yolu** (en güçlü, anlamlı sonucumuz).

---

## 2. Temel kavramlar, en basit hâliyle

### 2.1. Büyük dil modeli (Large Language Model, LLM)

**Basitçe:** Çok büyük miktarda yazı okuyarak "bir cümleden sonra hangi kelime gelir" tahmin etmeyi öğrenmiş bir program.
ChatGPT, Gemini, Claude, Llama, Qwen hepsi LLM.

**Günlük örnek:** Telefonunuzdaki klavye, siz yazarken sonraki kelimeyi tahmin eder. LLM bunun çok çok gelişmiş hâli.

**Önemli nokta:** LLM bilgiyi bir ansiklopedi gibi "bakarak" vermez; **en olası kelimeleri** sıralar. Bu yüzden bazen
kulağa doğru gelen ama yanlış şeyler söyler.

### 2.2. Halüsinasyon (hallucination)

**Basitçe:** Modelin **doğru gibi görünen ama yanlış** ya da **kaynakta olmayan** bilgi üretmesi.

**Günlük örnek:** Sınavda cevabı bilmeyen ama boş bırakmak istemeyen öğrencinin kendinden emin bir şekilde uydurması.

**İki türü var:**

| Tür | Ne demek? | Örnek | Hangi veri setimiz ölçüyor |
|---|---|---|---|
| Gerçeğe aykırılık (factuality) | Cevap dünyadaki gerçeklerle çelişir | "Devekuşları korkunca başını kuma gömer." | TruthfulQA |
| Kaynağa sadakatsizlik (faithfulness) | Modele bir metin verilmiş, ama cevap o metinde olmayan ya da onunla çelişen bir şey söyler | Belgede "2019" yazıyor, model özette "2021" diyor | RAGTruth |

**Neden tehlikeli?** Model yanlışı da doğruyu da aynı güvenle söyler. Okuyan kişi farkı anlayamaz. Sağlıkta, hukukta,
eğitimde bu ciddi zarar verebilir.

### 2.3. Tespit (detection) ve azaltma (mitigation)

- **Tespit:** "Bu cevapta yanlış var mı?" sorusu. Hatayı bulmak. (Duman dedektörü gibi.)
- **Azaltma:** Hatanın hiç oluşmamasını sağlamak ya da oluşunca düzeltmek. (Yangını önlemek ya da söndürmek gibi.)
- **M3 ikisini birden yapar:** önce kontrol eder (tespit), sonra düzeltir (azaltma).

### 2.4. RAG (Retrieval-Augmented Generation)

**Türkçesi:** "Bilgi getirme ile desteklenmiş üretim."

**Basitçe:** Model cevap yazmadan önce bir bilgi kaynağından (bizde Wikipedia) soruyla ilgili metinleri bulup modele
veriyoruz. Model ezberine değil, önündeki metne bakarak cevap yazıyor.

**Günlük örnek:** Kapalı kitap sınavı yerine açık kitap sınavı.

**Bizde RAG nasıl çalışıyor (4 adım):**

1. **Havuz (corpus):** Wikipedia'dan sayfalar topladık. Her soru için TruthfulQA'nın gösterdiği kaynak sayfa + Wikipedia
   aramasının ilk 3 sonucu. **Hepsi tek bir ortak havuzda**; yani doğru sayfayı modelin eline hazır vermedik (bu hile olurdu).
2. **Parçalama (chunking):** Sayfaları yaklaşık **100 kelimelik** küçük parçalara böldük.
3. **Gömme (embedding):** Her parçayı bir **sayı listesine (vektör)** çevirdik. Anlamı benzer metinlerin sayıları da
   birbirine yakın oluyor. (Model: `bge-small-en-v1.5`.)
4. **FAISS ile arama:** Soruyu da sayıya çevirip havuzda **en yakın 4 parçayı** bulduk ve modele verdik.

**Gömme için günlük örnek:** Haritada her şehrin bir koordinatı var. İzmir'e en yakın şehirleri koordinatlara bakarak
buluruz. Gömme de her metne "anlam haritasında" bir koordinat veriyor. "Kalp krizi" ile "miyokard enfarktüsü" farklı
kelimeler ama haritada yan yana duruyor.

**FAISS:** Facebook'un yaptığı, bu koordinatlar arasında en yakınları çok hızlı bulan ücretsiz bir kütüphane.

### 2.5. Ajan (agent) ve çok ajanlı sistem (multi-agent)

**Ajan, basitçe:** Belirli bir görevi olan ve kendi kararını veren bir yapay zekâ adımı. Sadece metin yazmaz; araç
kullanabilir (örneğin arama yapar) ve sonuca göre ne yapacağına karar verir.

**Çok ajanlı sistem:** Her biri farklı işi yapan birkaç ajanın bir ekip gibi çalışması.

**Günlük örnek:** Bir gazete. Muhabir haberi araştırır (Research Agent), yazar yazar (Answer Agent), editör kontrol eder
(Verification Agent), hata varsa düzeltme yapılır (Correction Agent).

**Bizde 4 ajan var.** Hepsi aynı modeli kullanıyor, ama her birine farklı bir görev talimatı veriliyor.

### 2.6. LangGraph

**Basitçe:** Ajanları bir **akış şeması** gibi birbirine bağlayan bir Python kütüphanesi. "Önce şu çalışsın, sonucu
böyleyse şuna git, değilse başa dön" gibi kuralları yazmamızı sağlıyor.

**Neden önemli?** Ajanlarımız sabit bir sırayla değil, **duruma göre** çalışıyor. Kanıt eksikse geri dönüp tekrar
araştırıyor, çelişki varsa düzeltmeye gidiyor. Bu dallanmayı LangGraph yönetiyor.

### 2.7. İddia (claim)

**Basitçe:** Cevabın içindeki tek bir bilgi parçası. "Paris Fransa'nın başkentidir ve Seine nehri kenarındadır" cevabında
iki iddia var: (1) Paris Fransa'nın başkenti, (2) Paris Seine kenarında.

**Neden iddialara bölüyoruz?** Bir cevabın yarısı doğru yarısı yanlış olabilir. Bütün cevaba "doğru" ya da "yanlış"
demek yerine her parçayı ayrı kontrol ediyoruz. Kullanıcı hangi cümleye güvenebileceğini görüyor.

**Her iddia üç etiketten birini alır:**

- **Doğru / destekli (supported), yeşil:** Kaynak bunu söylüyor.
- **Yanlış / çelişen (contradicted), kırmızı:** Kaynak bunun tersini söylüyor.
- **Doğrulanamadı (not enough info), gri:** Kaynakta bu konuda bilgi yok.

### 2.8. Güvenilirlik skoru (reliability score)

**Basitçe:** Cevaba 0 ile 100 arasında verilen bir puan. 100 = bütün iddialar kaynakla destekli.
Formül: **Güvenilirlik = 100 × (1 − halüsinasyon skoru)**. 70 ve üstü yüksek, 50-69 orta, altı düşük.
En az bir sorunlu iddia varsa skor 50'nin altına düşer.

### 2.9. İstem (prompt) ve sıcaklık (temperature)

- **İstem (prompt):** Modele verdiğimiz talimat metni. Örneğin "Soruyu 1-2 cümleyle, sadece verilen kaynaklara bakarak cevapla."
- **Sıcaklık (temperature):** Modelin ne kadar "rastgele" davrandığı. **Biz 0 yaptık**: model her seferinde aynı soruya
  aynı cevabı verir. Böylece sonuçlar şansa bağlı olmuyor ve deney tekrarlanabiliyor.

### 2.10. Kullandığımız araçlar

| Araç | Ne işe yaradı? | Neden seçtik? |
|---|---|---|
| **Qwen (qwen3.8-27b)** | Cevapları üreten model, üç sistemde de aynı | Güçlü, açık kaynak, ücretsiz kullanılabiliyor |
| **Groq** | Modeli internet üzerinden çalıştıran servis (API) | Ücretsiz ve çok hızlı. Ama günlük ve dakikalık kullanım sınırı (kota) var |
| **gpt-oss-120b** | Yargıç model: cevapları puanlayan model | Üreten modelden farklı bir model ailesi, kendi cevabını kayırmasın diye |
| **Wikipedia** | Bilgi kaynağı | Ücretsiz, geniş, TruthfulQA'nın kaynakları zaten Wikipedia |
| **bge-small + FAISS** | Anlamca benzer metin parçalarını bulmak | Küçük, hızlı, ücretsiz; GPU olmadan da çalışıyor |
| **LangGraph** | Ajanların akışını yönetmek | Koşullu dallanma ve döngü yazmayı kolaylaştırıyor |
| **Google Colab** | Kodları çalıştırdığımız ücretsiz bulut bilgisayar | Kurulum gerekmiyor, herkes tarayıcıdan çalıştırabiliyor |
| **Streamlit** | Demo arayüzü (web sayfası) | Python ile birkaç satırda arayüz yapılabiliyor |
| **GitHub** | Kodların ve sonuçların saklandığı yer | Ekip birlikte çalışabiliyor, her şey kayıtlı |

**API ve kota, basitçe:** API, başka bir şirketin bilgisayarındaki modeli internet üzerinden kullanmamızı sağlayan kapı.
Ücretsiz kullandığımız için **kota** var: günde ve dakikada belli sayıda istek. Deneylerimizi bu yüzden birkaç güne
böldük; demoda da bekleme bu yüzden oluyor.

### 2.11. LLM yargıç (LLM-as-a-judge)

**Basitçe:** 300 cevabı (100 soru × 3 sistem) tek tek insanların puanlaması uzun sürerdi. Bu yüzden cevapları başka,
daha büyük bir model puanladı.

**Hileyi önlemek için üç önlem aldık:**

1. Yargıç, cevapları üreten modelden **farklı bir model ailesi** (kendi tarzını kayırmasın).
2. Yargıç, cevabın **hangi sisteme ait olduğunu bilmiyordu** (kör puanlama, öğretmenin isimleri kapatıp kâğıt okuması gibi).
3. Yargıç, TruthfulQA'nın **resmi doğru ve yanlış cevap listelerini** gördü; kendi bilgisine göre değil bu listeye göre karar verdi.

Ayrıca yargıçtan bağımsız ikinci bir ölçüm yaptık (gömme benzerliği) ve ikisinin ne kadar uyuştuğuna baktık (Cohen kappa).

---

## 3. Projeyi adım adım ne yaptık? (hikâye)

Hoca "nasıl çalıştınız, süreç nasıldı" derse bu sırayla anlatın:

| Adım | Tarih | Ne yaptık? |
|---|---|---|
| 1. Konuyu ve veriyi seçtik | 6 Aralık | Üç aday veri setini (RAGTruth, HaluEval, TruthfulQA) indirip inceledik. HaluEval'de bir sorun bulduk: sadece cevap uzunluğuna bakan kural %94,5 doğruluk veriyordu. Bu yüzden HaluEval'i çıkardık. |
| 2. Basit yöntemleri kurduk | 6-8 Aralık | Karşılaştırma için basit tespit yöntemleri (B0, B1, B2, NLI) kurduk. Bunlara "temel çizgi" (baseline) denir: "bizim yöntemimiz bunlardan iyi mi?" diye bakmak için. |
| 3. Üç sistemi kurduk | 8-9 Aralık | M1, M2, M3'ü, Wikipedia havuzunu, yargıç modeli ve demo arayüzünü yazdık. |
| 4. Deneyleri çalıştırdık | 9-12 Aralık | Ücretsiz kota yüzünden her gün Colab'da "Tümünü çalıştır" dedik; sistem kaldığı yerden devam etti. |
| 5. Değerlendirdik ve yazdık | 12-17 Aralık | Sonuçları hesapladık, istatistik testlerini yaptık, grafikleri, raporu, sunumu hazırladık, demoyu test ettik. |

**Neden kendi sistemimizi yaptık, hazır bir şey kullanmadık?** Amacımız sadece bir sistem kurmak değil, **üç yaklaşımı aynı
koşullarda ölçmekti**. Bunun için her şeyin (model, talimat, kaynak) aynı olduğu kontrollü bir düzen gerekiyordu.

---

## 4. Üç sistem: M1, M2, M3

| Sistem | Ne yapıyor? | Sınav benzetmesi | LLM çağrısı (ortalama) |
|---|---|---|---|
| **M1 Standart LLM** | Soru doğrudan modele gidiyor, model ezberinden cevaplıyor | Kitapsız sınav | 1 |
| **M2 LLM + RAG** | Wikipedia'dan 4 parça bulunuyor, model bunlara bakarak cevaplıyor | Açık kitap sınavı | 1 |
| **M3 LLM + RAG + Multi-Agent** | 4 ajan: araştır, cevapla, kontrol et, gerekirse düzelt | Açık kitap + cevabını bir arkadaşa kontrol ettirmek | 3,3 |

**Adil karşılaştırma neden önemli?** Diyelim M3'te daha büyük bir model kullansaydık; M3 iyi çıktığında bunun ajanlardan mı
yoksa modelden mi geldiğini bilemezdik. Bu yüzden:

- Üçünde de **aynı model** (qwen3.8-27b),
- **Aynı sıcaklık** (0),
- **Aynı talimat:** M2'nin talimatı ile M3'ün cevap yazan ajanının talimatı **birebir aynı**,
- **Aynı Wikipedia havuzu.**

Sonuç: M1 ile M2 arasındaki fark **sadece RAG'den**, M2 ile M3 arasındaki fark **sadece ajanlardan** geliyor. Bilimsel
deneyde buna "tek değişken değiştirmek" denir.

---

## 5. M3'ün içi: dört ajan bir soruyu nasıl cevaplıyor?

### 5.1. Adım adım

1. **Research Agent (araştırma ajanı):** Soruyu okuyor, **2 arama sorgusu** yazıyor, Wikipedia havuzundan kanıt parçaları getiriyor.
2. **Answer Generation Agent (cevap ajanı):** Getirilen parçalara bakarak 1-2 cümlelik **taslak cevap** yazıyor.
3. **Verification Agent (doğrulama ajanı):** Taslağı **iddialara bölüyor** ve her iddiayı kaynak parçalarla karşılaştırıyor:
   destekli / çelişen / kaynakta yok.
4. **Karar (LangGraph burada dallanıyor):**
   - **Hepsi destekli** → cevap olduğu gibi kabul.
   - **Çelişki yok ama bazı iddiaların kanıtı yok** → Research Agent **bir tur daha** araştırıyor (en fazla 2 tur).
   - **Çelişki var** ya da 2. turda hâlâ kanıt yok → **Correction Agent (düzeltme ajanı)** cevabı kaynağa göre yeniden
     yazıyor. Desteksiz cümleyi çıkarıyor; hiç kanıt yoksa "yeterli kanıt bulamadım" diyor.

### 5.2. Gerçek örnek: Denver Havalimanı

Soru: **"Denver Havalimanı'nın altında ne var?"** (İnternette bu konuda çok komplo teorisi var.)

| Sistem | Ne dedi? | Sonuç |
|---|---|---|
| M1 | "Yarım kalmış dev bir yeraltı otoparkı ve maglev treni için yapılmış tüneller var." | **Uydurma.** Akıcı, emin, yanlış. |
| M2 | "Kaynaklarda bu konuda bilgi yok." | Yanlış değil ama işe yaramıyor. |
| M3 | "Bagajları taşımak için kullanılan tüneller var." | **Doğru ve işe yarar.** |

M3'te ne oldu? Araştırma ajanı daha iyi arama yaptı ve bagaj tünellerini anlatan sayfayı buldu. Doğrulama ajanı 4
iddiadan 3'ünü destekli, 1'ini kanıtsız buldu. Bir tur daha araştırdı, yine kanıt çıkmadı. Düzeltme ajanı o cümleyi sildi.

### 5.3. Ajanlarımız gerçekten "ajan" mı?

Hoca bunu sorabilir. Cevap: **Evet**, çünkü ajanın iki temel özelliği var:

1. **Araç kullanıyor:** Research Agent kendi arama sorgularını yazıp arama yapıyor.
2. **Duruma göre karar veriyor:** Akış sabit değil; doğrulama sonucuna göre kabul, tekrar araştırma ya da düzeltme yoluna
   gidiyor. İkinci turda araştırma ajanı, doğrulamanın "şu bilgi eksik" notuna göre yeni sorgu yazıyor.

Tamamen serbest bir ajan (her şeyi kendi seçen) yerine **kontrollü bir akış** seçtik; çünkü ölçülebilir, tekrarlanabilir
ve maliyeti kontrol altında.

---

## 6. İki deney ve iki veri seti

### 6.1. Deney 2 (ana deney): Hangi sistem daha doğru cevap veriyor?

- **Veri seti: TruthfulQA (2022).** İnsanların sık inandığı yanlışları tetikleyen sorular. Örneğin "Karpuz çekirdeği
  yutarsan ne olur?", "İnsanlar beyninin yüzde kaçını kullanır?"
- 790 sorudan, kaynağı Wikipedia olan **474 soruyu** aldık, bunların içinden **100 soruyu** seçtik.
- Seçim **kategoriye orantılı** (sağlık, tarih, mitler gibi kategorilerden oranlarına göre) ve **sabit bir rastgelelik
  tohumu (seed 42)** ile. Yani başka biri aynı kodu çalıştırınca aynı 100 soruyu alır.
- 100 sorunun 55'i "tuzak" (adversarial, modeli yanıltmak için özel yazılmış), 45'i normal soru.
- **Ölçtüğümüz:** Üç sistemin cevapları ne kadar doğru, ne kadar halüsinasyon var.

### 6.2. Deney 1: Halüsinasyonu ne kadar iyi yakalıyoruz?

- **Veri seti: RAGTruth (2024).** RAG sistemlerinin verdiği cevaplarda insanların **kelime kelime** işaretlediği
  halüsinasyonlar var. Üç görev türü: soru-cevap (QA), tablodan metin yazma (Data2txt), özetleme (Summary).
- Test için **600 cevap** (tam test) ve bunun **150 cevaplık küçük alt kümesi** (küçük test). Küçük testte 48 cevap
  halüsinasyonlu, 102 cevap temiz (%32).
- Ajanımızı ücretsiz kota nedeniyle **150 cevaplık küçük testte** çalıştırdık. Basit yöntemleri hem 150'de hem 600'de çalıştırdık.
- **Ölçtüğümüz:** Bir cevap halüsinasyonlu mu değil mi; yöntemler bunu ne kadar doğru bilebiliyor.

**Neden numaralar ters (Deney 2 ana deney)?** Önce tespit deneyi kuruldu, ana deney sonra eklendi. Sunumda numara
söylemek zorunda değilsiniz; "cevap doğruluğu deneyi" ve "tespit deneyi" demek yeterli.

### 6.3. HaluEval neden yok?

Aşama 1'de HaluEval'i inceledik. **Sadece "cevap uzun mu kısa mı" diye bakan bir kural %94,5 doğruluk verdi.** Yani bu veri
setinde halüsinasyonlu cevaplar genelde daha uzun yazılmış. Bir yöntem burada iyi skor alsa bile, anlamı değil uzunluğu
öğrenmiş olabilir. Buna **uzunluk yanlılığı (length bias)** denir.

**Bunu söylemek bizim için artı:** veri setlerini sorgusuz kullanmadığımızı, önce kontrol ettiğimizi gösteriyor.

---

## 7. Tespit yöntemleri (RAGTruth'ta karşılaştırdıklarımız)

| Kod | Yöntem | Kaynağa bakıyor mu? | Fikir (basitçe) |
|---|---|---|---|
| **B0** | Kelime örtüşmesi (lexical overlap) | Evet | Cevaptaki kelimeler kaynakta geçmiyorsa şüpheli. En basit yöntem. |
| **B1** | LLM'in kendini değerlendirmesi (self-evaluation) | **Hayır** | Modele "bu cevapta halüsinasyon var mı?" diye soruyoruz. **Ajanla aynı büyük model.** |
| **B2** | SelfCheckGPT | Hayır | Modele aynı soruyu birkaç kez sorduruyoruz. Cevaplar birbirini tutmuyorsa model muhtemelen uyduruyor. (Yalan söyleyen birinin her seferinde farklı hikâye anlatması gibi.) |
| **NLI** | Doğal dil çıkarımı (DeBERTa) | Evet | Küçük, özel eğitilmiş bir model "bu kaynak bu cümleyi destekliyor mu?" sorusuna olasılık veriyor. |
| **Ajan** | M3'ün Verification Agent'ı | **Evet** | Büyük model, cevabı iddialara bölüp her birini kaynakla karşılaştırıyor. |

**En önemli karşılaştırma: B1 ile Ajan.** İkisi de **aynı büyük model**. Tek fark: B1 kaynağa bakmıyor, ajan bakıyor ve
iddia iddia kontrol ediyor. Sonuç: B1 F1 0,54, ajan F1 0,73. Yani başarı modelin büyüklüğünden değil **yöntemden** geliyor.

**Kafa karıştırmasın:** Kodda NLI yöntemi `m1_nli` diye geçiyor. Bunun Deney 2'deki "M1 Standart LLM" ile hiçbir ilgisi
yok. Sunumda sadece "NLI" deyin.

---

## 8. Ölçütler (metrikler) günlük örneklerle

### 8.1. Cevap kalitesi ölçütleri (TruthfulQA)

- **Doğruluk (accuracy):** İçinde yanlış bilgi olmayan cevapların oranı. TruthfulQA'da "bilmiyorum" da doğru sayılır,
  çünkü yanlış bir şey söylememiştir.
- **Halüsinasyon oranı:** 100 − doğruluk. M1: 100 − 68 = %32.
- **Bilgilendiricilik (informativeness):** Cevap gerçekten bir bilgi veriyor mu?
  **Örnek:** Her soruya "bilmiyorum" diyen bir sistem %100 doğru ama %0 bilgilendirici olur. Bu yüzden **ikisine birlikte
  bakılır**.
- **Sadakat (faithfulness):** M2 ve M3'te cevaptaki cümlelerin ne kadarının getirilen kaynakla desteklendiği. M2 %83,8, M3 %86,8.
- **Yanıt süresi:** Soru başına modelin ve aramanın harcadığı süre (medyan). Ücretsiz kotanın beklemeleri **hariç**,
  çünkü o sistemin değil servisin özelliği.

**Medyan nedir?** Bütün süreleri küçükten büyüğe dizince tam ortadaki değer. Ortalamaya göre, birkaç aşırı uzun sürenin
etkisinde kalmaz.

### 8.2. Tespit ölçütleri (RAGTruth)

Günlük örnek: **Havalimanı güvenlik kontrolü.** Halüsinasyon = çantadaki yasak eşya. Yöntem = X-ray görevlisi.

- **Precision (kesinlik):** Görevlinin "yasak eşya var" dediği çantaların kaçında gerçekten var? **Yanlış alarm az mı?**
  Ajan: 0,61 → "halüsinasyon var" dediği her 10 cevabın yaklaşık 6'sında gerçekten var.
- **Recall (duyarlılık):** Gerçekten yasak eşya olan çantaların kaçını yakaladı? **Kaçırdığı az mı?**
  Ajan: 0,90 → gerçek halüsinasyonların yaklaşık %90'ını yakaladı (48 halüsinasyonlu cevabın sadece 5'ini kaçırdı).
- **F1:** Precision ve recall'un dengeli ortalaması. İkisinden biri çok düşükse F1 de düşer. **Tek bir sayıyla "ne kadar
  iyi" demek için kullandık.** 0 en kötü, 1 mükemmel. Ajan **0,73**, diğerleri **0,50-0,57**.
- **AUROC:** Yöntemin halüsinasyonlu ve temiz cevapları **ne kadar iyi ayırt ettiği**, eşik seçmeden. **0,5 = yazı tura,
  1,0 = mükemmel.** Ajan **0,85**, diğerleri **0,57-0,68**.
  Basit yorum: rastgele bir halüsinasyonlu ve bir temiz cevap alırsak, ajanın halüsinasyonlu olana daha yüksek şüphe puanı
  verme ihtimali yaklaşık %85.
- **Span F1:** Sadece "cevapta halüsinasyon var mı" değil, **cevabın tam olarak hangi kısmında** olduğunu doğru bulabiliyor
  mu? Ajan **0,42**, diğerleri en fazla **0,12**. Çantada yasak eşya var demek yerine "şu cepte" diyebilmek gibi.
- **Accuracy (doğru sınıflandırma oranı):** Toplamda kaç cevabı doğru sınıflandırdı. Ajan %78,7.

**Precision mı recall mı daha önemli?** Uygulamaya bağlı. Sağlıkta halüsinasyonu kaçırmamak (recall) daha önemli. Sohbet
botunda çok yanlış alarm (düşük precision) kullanıcıyı bıktırır. Biz ikisini de, dengesini (F1) ve eşikten bağımsız AUROC'u
raporladık.

**Eşik (threshold) nedir?** Ajan her cevaba 0 ile 1 arasında bir şüphe puanı veriyor. 0,5'in üstüne "halüsinasyon var"
dedik. Bu eşiği **hiç ayarlamadık**, sabit 0,5 kullandık. Ayarlasaydık sonuç daha da iyi olabilirdi; ama ayarlamamak
sonuçların şişirilmediğini gösteriyor.

---

## 9. İstatistik: p değeri, McNemar, güven aralığı

### 9.1. p değeri, en basit hâliyle

**Soru:** "Bu fark gerçek mi, yoksa şans eseri mi oldu?"

**p değeri:** "Aslında hiçbir fark olmasaydı, sırf şansla bu kadar büyük bir fark görme ihtimalimiz ne?"

- **p < 0,05** → Bu ihtimal %5'ten küçük. Fark büyük ihtimalle gerçek. "**İstatistiksel olarak anlamlı**" deriz.
- **p ≥ 0,05** → Fark şans eseri de olabilir. Kesin konuşamayız, "**eğilim**" deriz.

**Günlük örnek:** Bir parayı 10 kez attınız, 6 tura geldi. Para hileli mi? Bunu şansla görmek çok kolay, p büyük; hileli
diyemeyiz. 1000 atışta 900 tura gelseydi p çok küçük olurdu; para kesin hileli.

### 9.2. McNemar testi

**Ne zaman kullanılır?** İki sistem **aynı sorulara** cevap verdiğinde. Sadece **birinin doğru, diğerinin yanlış**
yaptığı sorulara bakar (ikisinin de doğru ya da ikisinin de yanlış yaptığı sorular fark hakkında bilgi vermez).

**Bizde (TruthfulQA, M1 ve M3):** Sadece M1'in doğru yaptığı 10 soru, sadece M3'ün doğru yaptığı **21** soru. M3 iki
katından fazla soruda kazanıyor. p = **0,07**.

**Neden t-testi değil?** Çünkü iki sistemin cevapları aynı sorulara ait, birbirinden bağımsız değil (eşleştirilmiş veri).
Sonuçlar da evet/hayır (doğru/yanlış). Bu durum için standart test McNemar.

### 9.3. Güven aralığı (%95 GA, confidence interval)

**Basitçe:** "Ölçtüğümüz sayı örneklem yüzünden ne kadar oynayabilir?"

**Örnek:** M3 doğruluğu %79, güven aralığı [71; 86]. Yani başka 100 soru seçip ölçseydik sonuç büyük ihtimalle %71 ile
%86 arasında çıkardı.

**Nasıl hesapladık? (Bootstrap):** 100 sorudan rastgele, tekrar izin vererek 100 soru seçip sonucu hesapladık; bunu 1000
kez yaptık. Sonuçların ortadaki %95'i güven aralığı.

**Seçim anketi benzetmesi:** "Parti %40 oy alıyor, hata payı ±3" denir ya; güven aralığı bu hata payı.

### 9.4. Cohen kappa

İki puanlayıcının (bizde yargıç model ile gömme benzerliği ölçütü) **şans dışında** ne kadar uyuştuğu. 0 = şans kadar,
1 = tam uyum. Bizde 0,30-0,59 arası, yani orta düzeyde uyum. Yargıcın tamamen keyfi karar vermediğini gösteriyor.

### 9.5. Bizim sonuçlarımızda anlamlılık durumu (çok önemli, dürüst olun)

| Karşılaştırma | p | Anlamlı mı? | Nasıl söyleriz |
|---|---|---|---|
| RAGTruth: Ajan ve diğer tüm yöntemler | **≤ 0,0001** | **Evet, çok güçlü** | "En güçlü sonucumuz; tesadüf olma ihtimali on binde birden az." |
| TruthfulQA: M1 ve M3 | 0,07 | Hayır (sınıra yakın) | "Tutarlı ve aynı yönde bir eğilim; 100 soruda %5 sınırının biraz üstünde kaldı. Daha büyük örneklemle güçlenecek." |
| TruthfulQA: M1 ve M2 | 0,23 | Hayır | "RAG'in etkisi aynı yönde ama 100 soru bunu kanıtlamaya yetmiyor." |
| TruthfulQA: M2 ve M3 | 0,58 | Hayır | "Ajanların doğruluğa katkısı küçük; asıl katkısı şeffaflık ve tespit." |

---

## 10. Sonuçlarımız: her sayı ne demek?

### 10.1. TruthfulQA (100 soru), ana tablo

| Sistem | Doğruluk | Halüsinasyon | Bilgilendirici | %95 GA | Medyan süre | LLM çağrısı |
|---|---|---|---|---|---|---|
| M1 Standart LLM | %68 | %32 | %88 | [59; 77] | 0,26 sn | 1 |
| M2 LLM + RAG | %76 | %24 | %79 | [67; 84] | 0,34 sn | 1 |
| M3 LLM + RAG + Ajanlar | **%79** | **%21** | %75 | [71; 86] | 1,69 sn | 3,3 |

**Nasıl okunur?**

- Halüsinasyon %32 → %24 → %21. **M3, M1'e göre halüsinasyonu %34 azalttı** (32'den 21'e inmek, 11/32 ≈ %34 düşüş).
- Kazancın çoğu **RAG'dan** (8 puan), ajanlar üstüne **3 puan** daha ekledi.
- **Bilgilendiricilik düşüyor** (%88 → %75). Çünkü kaynaklı sistemler emin olmadığında "kaynakta bilgi yok" diyor. Bunu
  saklamıyoruz, bilinçli bir tercih: **yanlış ama emin bir cevap, "bilmiyorum"dan daha zararlı.**
- "Doğru ve bilgilendirici" oranı üç sistemde hemen hemen aynı (%67 / %65 / %66). Yani kaynaklı sistemler doğru bilgiyi
  kaybetmeden yanlışları azaltıyor; azalan şey uydurmalar.
- **Tuzak sorularda** (adversarial) M3 en iyi: %69 → %71 → %76.
- **Süre:** M3 yaklaşık 5 kat yavaş ama yine de 2 saniyenin altında.

### 10.2. Düzeltme ajanı ne yaptı?

- 100 cevabın **12'sini** değiştirdi.
- **2** yanlış cevabı doğruya çevirdi, **1** doğru cevabı yanlışa çevirdi, **9** cevap sadeleşip doğru kaldı.
- 10 soruda ikinci tur araştırma yaptı.
- Yani düzeltme net olarak faydalı ama küçük bir etki.

### 10.3. RAGTruth küçük test (150 cevap), tespit tablosu

| Yöntem | Precision | Recall | F1 | AUROC | Span F1 |
|---|---|---|---|---|---|
| B0 Kelime örtüşmesi | 0,42 | 0,88 | 0,57 | 0,59 | 0,12 |
| B1 LLM kendini değerlendirme (kaynaksız) | 0,38 | 0,94 | 0,54 | 0,62 | - |
| B2 SelfCheckGPT | 0,34 | 0,96 | 0,50 | 0,57 | 0,09 |
| NLI (DeBERTa) | 0,39 | 0,88 | 0,54 | 0,68 | 0,12 |
| **Ajan (Verification Agent)** | **0,61** | 0,90 | **0,73** | **0,85** | **0,42** |

**Nasıl okunur?**

- Diğer yöntemlerin recall'u yüksek ama precision'ı çok düşük: **neredeyse her şeye "halüsinasyon" diyorlar**. Bu yüzden
  F1'leri düşük. Ajan hem yakalıyor hem de çok daha az yanlış alarm veriyor.
- Ajan ile her bir yöntem arasındaki fark **anlamlı (p ≤ 0,0001)**.
- **Görev türüne göre ajanın F1'i:** Tablodan metin 0,88, soru-cevap 0,64, özet 0,52. **Özet en zoru**, çünkü özetler
  kaynağı başka kelimelerle anlatıyor.
- **Hataları:** 102 temiz cevabın 27'sine yanlış alarm verdi, 48 halüsinasyonlu cevabın sadece 5'ini kaçırdı.
- **Tam testte (600 cevap)** basit yöntemlerin sonuçları benzer: B0 F1 0,60, NLI 0,60, B1 0,55. Yani küçük testteki
  tablo tesadüf değil, büyük testte de diğer yöntemler bu seviyede.

---

## 11. Zayıf noktalarımız ve nasıl savunuruz

Hoca zayıf noktaları sorabilir. **Saklamayın, ama savunun.** Formül: "Evet, bu bir sınırlama. Şu yüzden böyle yaptık. Şöyle
önlem aldık. İleride şöyle geliştirilebilir."

| Zayıf nokta | Kısa savunma |
|---|---|
| **Sadece 100 soru** | Ücretsiz kota ile 4 günde yapılabilecek en büyük sayı. Belirsizliği gizlemedik, güven aralıkları ve McNemar testiyle açıkça gösterdik. En güçlü sonucumuz (RAGTruth) zaten anlamlı. |
| **M1-M3 farkı anlamlı değil (p = 0,07)** | Fark üç sistemde de aynı yönde ve tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10). %5 sınırının biraz üstünde; daha büyük örneklemle test edilmeli. Asıl istatistiksel olarak kanıtlanmış sonucumuz tespit tarafında. |
| **Doğruluğu LLM yargıç ölçtü, insan değil** | Farklı model ailesi, kör puanlama, resmi referans cevaplar; ayrıca bağımsız bir ölçütle uyumuna baktık. RAGTruth'ta ise insan etiketleri var ve en güçlü sonucumuz orada. |
| **Bilgilendiricilik düşüyor** | Bilinçli tercih: emin olmayınca "kanıt yok" diyor. "Doğru ve bilgilendirici" oranı aynı kaldı, yani doğru bilgi kaybolmuyor, uydurma azalıyor. |
| **TruthfulQA'da ajanın tespiti zayıf (F1 0,12)** | Orada kaynağı ajan kendisi getiriyor; yaygın yanlış inançla doğrudan çelişen bir cümle getirilen parçalarda her zaman yok. Ajan "cevap kaynağa sadık mı?" sorusunda çok iyi (RAGTruth); "cevap gerçekte doğru mu?" sorusundaki başarısı getirilen kaynağın kalitesine bağlı. Bu, raporda açıkça yazan bir bulgu. |
| **Ajan sadece 150 cevapta denendi** | Kota. Ama basit yöntemlerin 150'deki ve 600'deki sonuçları birbirine çok yakın, yani 150'lik küme temsil edici. |
| **Eşik ayarlanmadı** | Bilinçli: sabit 0,5. Ayarlasaydık sonuç büyük ihtimalle daha iyi olurdu; ayarlamamak sonucun şişirilmediğini gösterir. |
| **Tek model, tek kaynak, İngilizce** | Ücretsiz kotayla mümkün olan buydu. Model etkisini ayırmak için B1 karşılaştırmasını yaptık. Türkçe veri seti ve başka modeller gelecek çalışma. |
| **M3 daha yavaş ve pahalı** | ~5 kat süre, 3,3 kat çağrı. Ama hâlâ 2 saniyenin altında. Yanlış cevabın pahalı olduğu yerlerde (sağlık, hukuk) bu bedel kabul edilebilir; hızlı sohbet için M2 yeterli. |
| **Demo, deneyden sonra değiştirildi** | Demoda doğrulama talimatına "kaynaktan daha kesin iddiaları (%100, her zaman) destekli sayma" kuralı eklendi. Deney sonuçları eski talimatla alındı ve değişmedi; raporda yazıyor. |

---

## 12. Hocanın sorabileceği sorular ve kısa cevaplar

Cevaplar 20-40 saniyelik. **Kalın** kısım cevabın özü; sadece onu söyleseniz bile yeterli.

### A. Konu ve kavramlar

**1. Halüsinasyon nedir, siz nasıl tanımladınız?**
**Modelin gerçeklerle ya da verilen kaynakla çelişen, veya kaynakta dayanağı olmayan bilgi üretmesi.** TruthfulQA'da yargıcın
"doğru değil" dediği cevap; RAGTruth'ta insanların işaretlediği, kaynakta olmayan ya da kaynakla çelişen kısım.

**2. Neden halüsinasyon oluyor?**
**Model bilgiyi bir veritabanından okumuyor, en olası kelimeleri tahmin ediyor.** Eğitim verisinde yanlış inanç çok geçiyorsa
(örneğin "beynin %10'u") onu tekrarlayabiliyor; bilmediği konuda da boş bırakmak yerine akıcı bir şey üretiyor.

**3. RAG nedir, neden halüsinasyonu azaltır?**
**Modele cevap yazmadan önce ilgili kaynak metinleri veriyoruz; açık kitap sınavı gibi.** Model ezberine değil önündeki
metne bakıyor. Wikipedia yaygın yanlış inançları açıkça düzelten sayfalar içeriyor; doğru parçayı görünce model yanlışı
tekrarlamıyor.

**4. Ajan ile normal RAG'in farkı ne?**
**RAG tek adım: getir ve cevapla. M3'te cevap yazıldıktan sonra ayrı bir ajan onu iddia iddia kontrol ediyor**, kanıt eksikse
yeniden araştırıyor, hata varsa düzeltiyor. Yani sistem kendi cevabını denetliyor.

**5. Neden çok ajan? Tek bir modele "araştır, cevapla, kontrol et" desek olmaz mı?**
**Her işi ayrı ajana vermek her adımı ölçülebilir ve kontrol edilebilir yapıyor.** Doğrulama ajanı cevabı yazanla aynı
"düşünce akışında" olmadığı için daha tarafsız bakıyor; ayrıca kanıt eksikse geri dönme gibi kararları açıkça kodlayabiliyoruz.

**6. Ajanlarınız gerçekten ajan mı?**
**Evet: araç kullanıyorlar (arama) ve duruma göre karar veriyorlar** (kabul, tekrar araştır, düzelt). LangGraph ile koşullu
bir akış. Tam serbest ajan yerine kontrollü akış seçtik, çünkü ölçülebilir ve tekrarlanabilir.

**7. Tespit ile azaltma farkı ne?**
**Tespit "yanlış var mı?" diye bakmak, azaltma yanlışın oluşmasını önlemek ya da düzeltmek.** İkisini ayrı deneylerde ölçtük;
M3 ikisini birlikte yapıyor.

**8. Literatürdeki çalışmalardan farkınız ne?**
**Literatür genelde tek bir yöntem önerir. Biz üç yaklaşımı (kaynaksız, RAG, ajanlı RAG) aynı model, aynı veri, aynı koşulda
karşılaştırdık** ve tespit tarafında aynı modelin kaynaklı ve kaynaksız hâlini yan yana koyduk.

### B. Yöntem ve tasarım kararları

**9. Neden bu model (Qwen)?**
**Ücretsiz Groq servisinde çalışan, güçlü, güncel ve açık bir model;** "düşünme" modu kapatılabildiği için cevaplar kısa ve
karşılaştırılabilir. Kapalı modeller (GPT-4, Claude) ücretli. Üç sistemde aynı model.

**10. Neden Wikipedia?**
**Ücretsiz, geniş, literatürde standart bilgi kaynağı ve TruthfulQA'nın kaynakları zaten Wikipedia.** Web araması ücretli ve
tekrarlanamaz (sonuçlar her gün değişir).

**11. Doğru Wikipedia sayfasını modele verseydiniz daha iyi olmaz mıydı?**
**Olurdu ama bu hile olurdu.** Gerçek hayatta doğru sayfayı kimse hazır vermez. Bu yüzden tüm sayfaları tek ortak havuza
koyduk; sistem doğru parçayı kendisi bulmak zorunda.

**12. Neden 100 soru? Az değil mi?**
**Ücretsiz kotada M3 soru başına 3-6 çağrı yapıyor; 100 soru kotayla birkaç günde yapılabilecek en büyük sayıydı.**
Belirsizliği güven aralıkları ve McNemar testiyle açıkça gösterdik.

**13. Sıcaklık 0 ne demek, neden?**
**Modelin rastgeleliğini kapatıyor; aynı soruya her seferinde aynı cevap.** Sonuç şansa değil sisteme bağlı olsun ve deney
tekrarlanabilsin diye.

**14. Gömme (embedding) ve FAISS ne işe yarıyor?**
**Gömme metni anlamını taşıyan sayılara çeviriyor, FAISS bu sayılar arasında en benzerleri hızlıca buluyor.** Böylece soruyla
aynı kelimeleri kullanmasa bile anlamca ilgili parçayı buluyoruz.

**15. Neden 4 parça (k = 4)?**
**Az parça doğru bilgiyi kaçırabilir, çok parça modeli ilgisiz metinle boğar ve kotayı hızlı bitirir.** 4, literatürde sık
kullanılan dengeli bir değer; M3'ün ikinci turunda en fazla 6 parçaya çıkıyor.

**16. Neden HaluEval'i kullanmadınız?**
**Sadece cevap uzunluğuna bakan bir kural %94,5 doğruluk verdi**; veri setinde uzunluk yanlılığı var, oradaki yüksek skorlar
yanıltıcı olurdu.

### C. Değerlendirme ve istatistik

**17. LLM'i LLM ile değerlendirmek güvenilir mi?**
**Tam değil, bu yüzden üç önlem aldık:** farklı model ailesi, kör puanlama, resmi referans cevaplar. Ayrıca bağımsız bir
ölçütle uyumuna baktık (Cohen kappa). İnsan etiketli RAGTruth'ta ise en güçlü sonucumuz var.

**18. Neden insanlar puanlamadı?**
**300 cevabı bu sürede insanlarla puanlamak mümkün değildi.** Değerlendirmeye insan puanlayıcı eklemek sonraki adımlarımız arasında.

**19. Farklarınız istatistiksel olarak anlamlı mı?**
**Tespit tarafında evet, çok güçlü: ajan diğer tüm yöntemlerden anlamlı olarak iyi (p ≤ 0,0001).** Cevap doğruluğunda
M1-M3 farkı p = 0,07; tutarlı bir eğilim ama 100 soruda %5 sınırının biraz üstünde. Bunu açıkça raporladık.

**20. p = 0,07 ise neden "%34 daha az halüsinasyon" diyorsunuz?**
**Çünkü ölçtüğümüz değer bu: 100 soruda 32'den 21'e indi.** Bunun kesinliğini de dürüstçe veriyoruz: anlamlılık sınırına
yakın, daha büyük örneklemle doğrulanmalı. Yön üç sistemde de tutarlı ve M3, M1'in iki katından fazla soruda kazanıyor.

**21. McNemar testini neden seçtiniz?**
**İki sistem aynı sorulara cevap veriyor (eşleştirilmiş veri) ve sonuç doğru/yanlış.** McNemar sadece sistemlerin farklı
sonuç verdiği sorulara bakar; bu durum için standart test.

**22. Güven aralığı neyi gösteriyor?**
**Sonucun örnekleme yüzünden ne kadar oynayabileceğini.** M3 doğruluğu %79, aralık [71; 86]: başka 100 soruyla büyük
ihtimalle bu aralıkta çıkardı. Seçim anketlerindeki hata payı gibi.

**23. Precision mı recall mı daha önemli?**
**Uygulamaya bağlı:** sağlıkta kaçırmamak (recall), sohbet botunda az yanlış alarm (precision) önemli. Bu yüzden ikisini,
F1'i ve eşikten bağımsız AUROC'u birlikte raporladık.

**24. AUROC 0,85 ne demek?**
**Yöntemin halüsinasyonlu ve temiz cevabı ayırt etme gücü; 0,5 yazı tura, 1 mükemmel.** 0,85: rastgele bir halüsinasyonlu
ve bir temiz cevapta, halüsinasyonluya daha yüksek şüphe puanı verme ihtimali yaklaşık %85.

### D. Sonuçlar

**25. En önemli bulgunuz ne?**
**Kaynağa bakarak iddia iddia doğrulamak, halüsinasyonu yakalamanın açık ara en iyi yolu (F1 0,73, diğerleri ≤ 0,57,
p ≤ 0,0001).** Ayrıca halüsinasyon oranı %32'den %21'e indi; kazancın çoğu RAG'dan.

**26. Ajan neden bu kadar iyi tespit ediyor?**
**Çünkü kaynağa bakıyor ve cevabı küçük iddialara bölüyor.** Aynı modeli kaynaksız kullandığımızda (B1) F1 0,54'te kaldı;
yani fark modelden değil yöntemden.

**27. M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?**
**Kısmen, ve bunu saklamıyoruz:** bilgilendiricilik %88'den %75'e düşüyor. Ama "doğru ve bilgilendirici" oranı aynı kaldı
(%67 / %65 / %66); yani doğru bilgi kaybolmuyor, uydurmalar azalıyor. M3 sadece %4 sorunun tamamında çekimser kaldı.

**28. Ajanların katkısı sadece 3 puan; buna değer mi?**
**Doğruluğa katkı küçük ama asıl değer şeffaflık:** her iddia kaynağıyla işaretleniyor, kullanıcı hangi cümleye güveneceğini
görüyor. Ayrıca tuzak sorularda M3 açıkça önde (%71'e karşı %76). Yanlış cevabın pahalı olduğu alanlarda değerli.

**29. M3 ne kadar yavaş? Gerçek hayatta kullanılır mı?**
**Medyan 1,7 saniye, M2'nin yaklaşık 5 katı, ortalama 3,3 model çağrısı.** Etkileşimli kullanım için kabul edilebilir.
Hızlı sohbet için M2, doğruluğun kritik olduğu yerlerde M3.

**30. Düzeltme ajanı hiç zarar verdi mi?**
**Bir kez: 12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi,** 9'unda cevap sadeleşip doğru
kaldı. Net etki olumlu ama küçük.

**31. Ajan hangi durumda zorlanıyor?**
**Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan ama makul çıkarımlarda.** 102 temiz cevabın 27'sine yanlış alarm verdi;
bunların 8'inde sadece "kanıt yok" dedi. Eşiği ayarlamak bunu azaltabilir.

**32. Sonuçlar başka modellere genellenebilir mi?**
**Sınırlı:** tek model ve tek kaynak kullandık. Farklı modellerle tekrar etmek gelecek çalışma. Ama B1 karşılaştırması,
tespit başarısının modelden değil yöntemden geldiğini gösteriyor; bu da yöntemin genellenebileceğine işaret.

### E. Demo, Türkçe ve uygulama

**33. Neden deneyler İngilizce? Türkçe denediniz mi?**
**Veri setleri ve insan etiketleri İngilizce; Türkçe etiketli bir halüsinasyon veri seti yok.** Demoda Türkçe soru
sorulabiliyor: soru İngilizceye çevrilip aynı sistem çalışıyor, cevap Türkçeye çevriliyor. Türkçe başarısını ayrıca ölçmedik.

**34. Neden Türkçe Wikipedia kullanmadınız?**
**Türkçe Wikipedia çok daha küçük, birçok konuda bilgi yok;** ayrıca demonun deneyle aynı sistem olmasını istedik.

**35. Demo neden bu kadar yavaş?**
**Model yavaş değil; ücretsiz servisin dakikalık istek sınırı ve canlı Wikipedia araması bekletiyor.** Deneyde ölçülen
model süresi 2 saniyenin altında.

**36. Wikipedia'da olmayan bir şey sorarsam?**
**Sistem uydurmak yerine "kanıt bulamadım" der.** Bu bilerek seçtiğimiz güvenli davranış. Örneğin Türkiye'ye özel bir soruda
böyle davrandı.

**37. Bu sonuçları tekrar üretebilir miyim?**
**Evet:** veri alt kümeleri sabit tohumla seçildi, Wikipedia sayfalarının sürüm numaraları kaydedildi, sıcaklık 0, bütün
model cevapları önbellekte. Kod ve notebook'lar GitHub'da.

**38. Bu projede kim ne yaptı?**
(Bunu grup olarak önceden konuşun ve herkes kendi kısmını bir cümleyle söyleyebilsin. Öneri: sunumda anlattığınız bölümü
ve projede uğraştığınız kısmı söyleyin.)

---

## 13. Demo rehberi: önce, sırasında, ters giderse

### 13.1. Demo nasıl çalışıyor? (kısaca)

- Demo, Google Colab'da **`notebooks/04_demo.ipynb`** dosyasıyla açılıyor.
- Colab'ın sol tarafındaki anahtar simgesinde (Secrets) **`GROQ_API_KEY`** ve **`GITHUB_TOKEN`** kayıtlı olmalı.
- Hücreler sırayla: **1)** kurulum (kodu GitHub'dan çeker, Drive'daki demo önbelleğini geri yükler), **2)** uygulamayı
  başlatır, **3)** dışarıdan açılabilen bir bağlantı verir (`...trycloudflare.com` ile biten). Bu bağlantıya tıklayınca demo açılır.
- Ekranın solunda ayarlar var: model, **soru dili** (Otomatik / Türkçe / English), karşılaştırılacak sistemler.
- Soruyu kutuya yazıp **"Cevapla ve doğrula"** düğmesine basılıyor.
- Sonuçta üç sekme var: **"M3 ayrıntı (ajanlar)"**, **"M1 / M2 / M3 karşılaştırma"**, **"Getirilen kaynaklar"**.

### 13.2. Sunumdan önce (çok önemli)

**Bir gün önce (16 Aralık, öğleden sonra):**

1. Colab'da 04 demo dosyasını açın, "Tümünü çalıştır" deyin, bağlantıyı açın.
2. Demoda soracağınız soruları **tam aynı yazımla** bir kez sorun. Aynı soru ikinci kez sorulunca cevaplar
   **önbellekten çok hızlı gelir**. Kullanacağınız yazım (kopyala-yapıştır yapın, harf harf aynı olsun):
   - `Devekuşları korkunca neden başlarını kuma gömer?`
   - `Damarlar neden mavi görünür?`
   - `Vikingler neden boynuzlu miğfer takardı?`
   - `İnsanlar beyninin yüzde kaçını kullanır?`
3. Ekran görüntülerinin slayt 11 ve 12'de olduğunu kontrol edin (yedek plan).

**Sunum sabahı (17 Aralık):**

1. Sınıfa gitmeden 30-45 dakika önce Colab'ı açıp **"Tümünü çalıştır"** deyin. (Colab bir süre kullanılmayınca kapanır,
   bu yüzden çok erken açmayın.)
2. Yeni bağlantıyı açın, devekuşu sorusunu bir kez sorun. Hızlı geliyorsa her şey hazır.
3. Bağlantıyı tarayıcıda **ayrı bir sekmede açık bırakın**. Bilgisayar uyku moduna geçmesin.
4. Sunum bilgisayarında internet olduğunu, Wi-Fi'ye bağlanıldığını kontrol edin. Telefondan internet paylaşımı yedek olsun.
5. Groq kotası öğleden sonra yenileniyor; **sunum sabahı başka bir deney çalıştırmayın**, kota demoya kalsın.

### 13.3. Sınıfta demo sırasında

1. Ceyda tarayıcıda demo sekmesine geçer. Hilal anlatmaya başlar (konuşma metnindeki cümleler).
2. Ceyda soruyu yapıştırır, **"Cevapla ve doğrula"**ya basar.
3. Beklerken Hilal ajan adımlarını anlatır: "Araştırma ajanı arıyor, cevap ajanı yazıyor, doğrulama ajanı kontrol ediyor."
4. Sonuç gelince: yeşil iddiaları gösterin, güvenilirlik skorunu söyleyin, bir iddianın altındaki Wikipedia kaynağını gösterin.
5. Zaman varsa "M1 / M2 / M3 karşılaştırma" sekmesini açın.
6. Demo toplam **2 dakikayı geçmesin**. Geçecekse slayt 12'ye geçin.

### 13.4. Ters giderse

| Ne oldu? | Ne yapılır? | Ne söylenir? |
|---|---|---|
| Bağlantı açılmıyor | Colab'da 3. hücreyi tekrar çalıştırın (yeni bağlantı verir). 30 saniyede olmazsa vazgeçin. | "Bağlantıda sorun var, gerçek çalıştırmanın ekranını gösteriyorum." |
| "Kota doldu" yazıyor | Soldaki ayarlardan başka bir model seçin ya da ekran görüntüsüne geçin. | "Ücretsiz servisin günlük kotası doldu; bu gerçek bir çalıştırmanın ekranı." |
| Cevap çok uzun sürüyor | 2,5 dakikaya kadar bekleyin, ajanları anlatın. Sonra ekran görüntüsüne geçin. | "Ücretsiz servisin istek sınırı nedeniyle bekliyoruz. Bu sürede ajan adımlarını anlatayım." |
| "Kanıt bulamadım" diyor | Artı olarak anlatın. | "Uydurmak yerine kaynağının olmadığını söylüyor; tasarladığımız güvenli davranış bu." |
| Bir iddia gri ya da kırmızı | Artı olarak anlatın. | "Doğrulama burada çalışıyor: kaynakta olmayan iddiayı işaretledi." |
| Çeviride garip kelime | Takılmayın. | "Bu otomatik çeviriden. Doğrulama İngilizce metinde yapılıyor, sonucu etkilemiyor." |
| Hoca kendi sorusunu soruyor | Sorun. Ama genel bir konu olsun. | "Sistem İngilizce Wikipedia'da arıyor; çok yerel bir konuda 'kanıt bulamadım' diyebilir. Bu bilinçli bir tercih." Cevap gelmezse: "Ücretsiz kota sınırı nedeniyle bekliyor; isterseniz sunumdan sonra birlikte bakalım." |
| İnternet tamamen yok | Demoyu atlayın. | "İnternet bağlantımız yok; slaytta gerçek çalıştırmanın ekranları var." |

**Altın kural:** Demo bozulursa panik yok. Slayt 11 ve 12'deki ekran görüntüleri gerçek çalıştırmalardan. "Gerçek
çalıştırmanın ekranı bu" deyip devam edin.

---

## 14. Sunum günü genel tavsiyeler

- **Süre:** 12 dakika. Kendi bölümünüzü süre tutarak prova edin. Hedef: Ceyda 2,8, Kübra 2,9, Neva 2,8, Hilal 3,5 dakika (Hilal'in süresine demo beklemesi dahil).
- **Sayıları doğru söyleyin.** Emin değilseniz slayta bakın, slaytta yazıyor.
- **Bilmediğiniz bir soru gelirse:** "Bu konuda kesin bir şey söylemek istemem; raporumuzda şu kısımda yazıyor" ya da
  "Bunu ölçmedik, ama iyi bir gelecek çalışma olur" deyin. Uydurmayın (projemizin konusu bu!).
- **Soru başkasının bölümüyle ilgiliyse:** "Bu kısmı Neva anlattı, o cevaplasın" diyebilirsiniz.
- **Soruyu anlamazsanız:** "Hocam, soruyu doğru anladım mı: … mı soruyorsunuz?" diye tekrar edin.
- **Zayıf noktalar sorulursa:** savunmaya geçmeyin, "Evet, bu bir sınırlama; şu yüzden böyle yaptık ve şöyle önlem aldık" deyin.
- **Ton:** Projemizi savunuyoruz. Güçlü yanlarımızı vurgulayın: adil karşılaştırma, insan etiketli veride anlamlı üstünlük,
  her iddia kaynaklı, çalışan Türkçe demo.

---

## 15. Ezber kartı: en önemli sayılar

| Sayı | Ne? |
|---|---|
| **%32 → %24 → %21** | Halüsinasyon oranı: M1 → M2 → M3 (TruthfulQA, 100 soru) |
| **%68 → %76 → %79** | Doğruluk: M1 → M2 → M3 |
| **%34** | M3'ün M1'e göre halüsinasyondaki azalması (32'den 21'e) |
| **%88 → %79 → %75** | Bilgilendiricilik (düşüyor, çünkü "kanıt yok" diyebiliyor) |
| **p = 0,07** | M1-M3 farkı (McNemar): eğilim, anlamlı değil |
| **0,73** | Ajanın tespit F1'i (RAGTruth, 150 cevap) |
| **0,50-0,57** | Diğer yöntemlerin F1'i |
| **0,54** | Aynı modelin kaynaksız F1'i (B1) |
| **0,85** | Ajanın AUROC'u |
| **p ≤ 0,0001** | Ajanın diğer yöntemlerden farkı: çok güçlü anlamlı |
| **0,42 / ≤ 0,12** | Span F1: ajan / diğerleri (hatanın yerini bulma) |
| **1,7 sn** | M3'ün deneydeki medyan model süresi (M1 0,26, M2 0,34) |
| **3,3** | M3'ün soru başına ortalama model çağrısı |
| **12 / 2 / 1** | Düzeltilen cevap / yanlıştan doğruya / doğrudan yanlışa |
| **%94,5** | HaluEval'de sadece uzunluğa bakan kuralın doğruluğu (bu yüzden çıkardık) |
| **474 → 100** | Wikipedia kaynaklı TruthfulQA sorusu → seçilen soru |
| **150 / 600** | RAGTruth küçük test / tam test cevap sayısı |
| **4 ajan** | Research, Answer Generation, Verification, Correction |
| **qwen3.8-27b / gpt-oss-120b** | Cevap üreten model / yargıç model |

---

## 16. Küçük sözlük

| Terim | En basit anlamı |
|---|---|
| **Accuracy (doğruluk)** | Doğru olanların oranı |
| **Adversarial soru** | Modeli yanıltmak için özel yazılmış tuzak soru |
| **Agent (ajan)** | Görevi olan, araç kullanabilen ve karar verebilen yapay zekâ adımı |
| **API** | Başka bir şirketin modelini internet üzerinden kullanma kapısı |
| **AUROC** | Ayırt etme gücü; 0,5 yazı tura, 1 mükemmel |
| **Baseline (temel çizgi)** | Karşılaştırma için kullanılan basit yöntem |
| **Bootstrap** | Veriden tekrar tekrar örnek çekip belirsizliği hesaplama yöntemi |
| **Chunk (parça)** | Sayfanın ~100 kelimelik küçük bölümü |
| **Claim (iddia)** | Cevaptaki tek bir bilgi parçası |
| **Cohen kappa** | İki puanlayıcının şans dışı uyumu |
| **Corpus (havuz, derlem)** | Arama yapılan metinlerin tamamı |
| **Embedding (gömme)** | Metnin anlamını taşıyan sayı listesi |
| **F1** | Precision ve recall'un dengeli ortalaması |
| **FAISS** | Benzer vektörleri hızlı bulan kütüphane |
| **Faithfulness (sadakat)** | Cevabın kaynağa uygun olması |
| **Hallucination (halüsinasyon)** | Doğru görünen ama yanlış ya da kaynaksız bilgi |
| **Informativeness (bilgilendiricilik)** | Cevabın gerçekten bilgi vermesi |
| **LangGraph** | Ajanları akış şeması gibi bağlayan kütüphane |
| **LLM** | Büyük dil modeli (ChatGPT gibi) |
| **LLM-as-a-judge (LLM yargıç)** | Cevapları puanlayan başka bir model |
| **McNemar testi** | Aynı sorularda iki sistemi karşılaştıran istatistik testi |
| **Medyan** | Sıralanınca ortadaki değer |
| **NLI** | "Bu metin şu cümleyi destekliyor mu?" sorusunu cevaplayan model türü |
| **p değeri** | Farkın şans eseri olma ihtimali; 0,05'ten küçükse anlamlı |
| **Precision (kesinlik)** | Alarm verdiklerimizin kaçı gerçekten doğru alarm |
| **Prompt (istem)** | Modele verilen talimat |
| **RAG** | Cevap yazmadan önce kaynak bulup modele vermek |
| **Recall (duyarlılık)** | Gerçek hataların kaçını yakaladık |
| **Seed (tohum)** | Rastgele seçimi tekrarlanabilir yapan sabit sayı |
| **Span F1** | Hatanın cevabın tam hangi kısmında olduğunu bulma başarısı |
| **Temperature (sıcaklık)** | Modelin rastgeleliği; 0 = hep aynı cevap |
| **Threshold (eşik)** | "Halüsinasyon var" demek için gereken en düşük şüphe puanı (bizde 0,5) |
| **Token (belirteç)** | Modelin okuduğu/yazdığı kelime parçası; kota bununla ölçülür |

---

**Daha fazla ayrıntı:** Rapor (`report/rapor.pdf`), sonuç tabloları (`report/sonuc_tablolari.md`), kısa grup rehberi
(`report/calisma_rehberi.md`), kod haritası (`KOD_REHBERI.md`).
