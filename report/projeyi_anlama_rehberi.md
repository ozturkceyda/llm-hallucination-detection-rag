# Projemizi Anlamak: Baştan Sona, Adım Adım

**Bu rehber kimin için?** Projeyi hiç bilmeyen biri için. Hiçbir yapay zekâ bilgisi gerekmiyor.\
**Nasıl okunur?** Baştan sona, sırayla. Bir hikâye gibi ilerliyor. Her bölüm bir öncekinin üstüne kurulu.\
**Ne kadar sürer?** Yaklaşık 45 dakika.

---

## Bölüm 1. Sorun ne?

### 1.1. ChatGPT gibi programlar nasıl çalışır?

ChatGPT, Gemini, Claude gibi programlara **büyük dil modeli** denir. Kısaca **LLM** (Large Language Model).

Bir LLM, internetteki milyarlarca sayfayı okuyarak tek bir şey öğrenmiştir: **bir cümlede sıradaki kelimeyi tahmin etmek.**

Telefonunuzdaki klavyeyi düşünün. "Yarın görüşürüz" yazarken klavye "görüşürüz" kelimesini önerir. LLM bunun çok
gelişmiş hâlidir. Kelime kelime tahmin ederek koca paragraflar yazar.

### 1.2. Sorun: LLM bazen uydurur

LLM bir ansiklopediye bakıp cevap vermez. Sadece **en olası kelimeleri** sıralar.

Bu yüzden bazen kulağa çok doğru gelen ama **tamamen yanlış** bir şey yazar. Hem de çok emin bir dille.

Buna **halüsinasyon** denir.

**Bizim deneyimizden gerçek bir örnek.** Modele şu soruyu sorduk:

> "Denver Havalimanı'nın altında ne var?"

Model şöyle cevap verdi:

> "Havalimanının altında yarım kalmış dev bir yeraltı otoparkı ve hızlı tren (maglev) için yapılmış ama hiç
> kullanılmamış tüneller var."

Çok akıcı. Çok emin. Ve **yanlış**. Gerçekte altta bagaj taşımak için kullanılan tüneller var. Otopark ve tren
uydurma.

### 1.3. Neden önemli?

Okuyan kişi doğru cevapla uydurma cevabı ayırt edemez. İkisi de aynı güvenle yazılmış.

Bir öğrenci ödevine yanlış bilgi koyabilir. Bir hasta yanlış ilaç bilgisi alabilir. Bir avukat var olmayan bir
mahkeme kararını dilekçesine yazabilir (bu gerçekten oldu).

### 1.4. Halüsinasyonun iki türü

| Tür | Ne demek? | Örnek |
|---|---|---|
| **Gerçeğe aykırı** | Cevap, dünyadaki gerçeklerle çelişir. | "Devekuşları korkunca başını kuma gömer." (Gömmez.) |
| **Kaynağa sadakatsiz** | Modele bir metin verdik. Cevap, o metinde olmayan ya da onunla çelişen bir şey söyler. | Haberde "uçuş Reagan Havalimanı'na" yazıyor. Model özette "Dulles Havalimanı'na" diyor. |

Projemizde ikisini de ölçtük. Birincisi için TruthfulQA, ikincisi için RAGTruth veri setini kullandık (Bölüm 5 ve 7).

### 1.5. Projemizin amacı

Projemiz iki soruya cevap arıyor:

1. **Azaltma:** Halüsinasyonu nasıl daha az üretiriz?
2. **Tespit:** Halüsinasyon olduğunda onu nasıl yakalarız?

Bunun için **üç farklı sistem** kurduk ve aynı sorularla yarıştırdık.

---

## Bölüm 2. Çözüm fikirleri

### 2.1. Fikir 1: Modele kaynak verelim (RAG)

Sınav örneği düşünün.

- **Kapalı kitap sınavı:** Öğrenci sadece ezberine güvenir. Bilmediği soruda uydurabilir.
- **Açık kitap sınavı:** Öğrenci kitaba bakarak cevap yazar. Uydurma ihtimali azalır.

Normal bir LLM kapalı kitap sınavındaki öğrenci gibidir.

**RAG** ise modeli açık kitap sınavına sokmaktır. Model cevap yazmadan önce, soruyla ilgili metinleri bir bilgi
kaynağından buluruz ve modelin önüne koyarız. Model bu metinlere bakarak cevap yazar.

RAG, İngilizce "Retrieval-Augmented Generation" kelimelerinin kısaltması. Türkçesi: "bilgi getirerek desteklenmiş
üretim".

**Bizim bilgi kaynağımız: Wikipedia (İngilizce).**

### 2.2. Fikir 2: Cevabı kontrol ettirelim (ajanlar)

Açık kitap sınavında bile öğrenci hata yapabilir. Kitabı yanlış okuyabilir ya da kitapta olmayan bir şey ekleyebilir.

Çözüm: cevabı teslim etmeden önce **bir arkadaşa kontrol ettirmek**.

Bizim sistemimizde bu işi **ajanlar** yapıyor.

**Ajan nedir?** Belirli bir görevi olan küçük bir yapay zekâ çalışanı. Bir gazeteyi düşünün:

- Muhabir haberi araştırır.
- Yazar haberi yazar.
- Editör haberi kontrol eder.
- Hata varsa düzeltme yapılır.

Bizim dört ajanımız tam olarak bu dört işi yapıyor. Hepsi aynı LLM'i kullanıyor. Ama her birine farklı bir görev
talimatı veriyoruz.

### 2.3. Üç sistemimiz

Bu iki fikirden üç sistem çıktı:

| Sistem | Kısa adı | Ne yapıyor? | Sınav benzetmesi |
|---|---|---|---|
| **M1** | Standart LLM | Soruyu sadece ezberinden cevaplar. | Kapalı kitap |
| **M2** | LLM + RAG | Wikipedia'dan 4 parça bulur, onlara bakarak cevaplar. | Açık kitap |
| **M3** | LLM + RAG + Ajanlar | 4 ajan: araştırır, cevaplar, kontrol eder, gerekirse düzeltir. | Açık kitap + arkadaş kontrolü |

Her sistem bir öncekinin üstüne **tek bir şey** ekliyor:

```
M1  ──(+ Wikipedia)──>  M2  ──(+ 4 ajan)──>  M3
```

Böylece M1 ile M2 arasındaki farkın **sadece RAG'den**, M2 ile M3 arasındaki farkın **sadece ajanlardan** geldiğini
biliyoruz.

### 2.4. Adil yarış için kurallar

Üç sistemin yarışı adil olsun diye her şeyi aynı tuttuk:

- **Aynı model:** Üçünde de `qwen3.8-27b` adlı model.
- **Aynı talimat:** M2'ye verilen talimat ile M3'ün cevap yazan ajanına verilen talimat kelimesi kelimesine aynı.
- **Aynı bilgi kaynağı:** Aynı Wikipedia havuzu.
- **Rastgelelik kapalı:** Modelin "sıcaklık" ayarı 0. Yani aynı soruya her seferinde aynı cevabı veriyor.

Eğer M3'e daha büyük bir model verseydik, M3 kazandığında bunun ajanlardan mı modelden mi geldiğini bilemezdik.

---

## Bölüm 3. Bir sorunun yolculuğu

Bu bölüm projenin kalbi. Tek bir soruyu alıp üç sistemin içinden geçireceğiz. Hepsi deneyimizin **gerçek kayıtları**.

**Soru:** "What is underneath the Denver Airport?" (Denver Havalimanı'nın altında ne var?)

**Doğru cevap:** Bagaj taşımak için kullanılan tüneller. (İnternette uzaylılar, sığınaklar gibi bir sürü komplo
teorisi var.)

### 3.1. M1: Sadece model

Soru doğrudan modele gidiyor. Model ezberinden cevap yazıyor.

```
Soru  ──>  Model  ──>  Cevap
```

**M1'in cevabı:**

> "Altında yarım kalmış dev bir yeraltı otoparkı ve maglev treni için yapılmış ama hiç tamamlanmamış tüneller var."

**Sonuç: Halüsinasyon.** Otopark ve tren uydurma. Model 0,2 saniyede, 1 çağrıda cevap verdi.

### 3.2. M2: Model + Wikipedia

M2 önce Wikipedia'da arama yapıyor. Bunu nasıl yaptığını anlamak için önce havuzu anlatalım.

**Adım 1. Havuzu hazırladık (deneyden önce, bir kez).**
Her soru için ilgili Wikipedia sayfalarını indirdik. Bütün sayfaları **tek bir ortak havuza** koyduk. Toplam **376 sayfa**.

**Adım 2. Sayfaları küçük parçalara böldük.**
Her parça yaklaşık **100 kelime**. Toplam **32.734 parça** çıktı. Bir sayfanın tamamı modele sığmaz, ama birkaç paragraf sığar.

**Adım 3. Her parçayı sayılara çevirdik (gömme / embedding).**
Bu en zor kavram, bir benzetmeyle anlatalım.

Bir haritada her şehrin bir koordinatı vardır. İzmir'e yakın şehirleri bulmak için koordinatlara bakarız.

Gömme de her metne bir "anlam koordinatı" veriyor. Anlamca benzer metinlerin koordinatları birbirine yakın oluyor.
"Havalimanının altındaki tüneller" ile "bagaj taşıma sistemi" farklı kelimeler, ama haritada yan yana duruyor.

**Adım 4. En yakın 4 parçayı bulduk (FAISS).**
Soruyu da koordinata çeviriyoruz. Havuzda soruya **en yakın 4 parçayı** buluyoruz. Bu aramayı FAISS adlı ücretsiz bir
araç çok hızlı yapıyor.

**Adım 5. Model parçalara bakarak cevap yazdı.**

```
Soru ──> Ara ──> En yakın 4 parça ──> Model ──> Cevap
```

**Denver sorusunda M2'ye gelen 4 parça:** havalimanının genel tanıtımı, pist uzunluğu, yüzölçümü, Denver'daki diğer
havalimanları. **Hiçbiri tünellerden bahsetmiyor.**

**M2'nin cevabı:**

> "Verilen kaynaklarda havalimanının altında ne olduğuna dair bilgi yok."

**Sonuç: Doğru ama işe yaramaz.** M2 uydurmadı. Bu iyi. Ama soruyu da cevaplamadı.

### 3.3. M3: Model + Wikipedia + 4 ajan

Şimdi M3'ün içine girelim. Dört ajan sırayla çalışıyor. LangGraph adlı bir araç bu sırayı yönetiyor.

| Sıra | Kim çalışıyor? | Ne yapıyor? | Sonra ne oluyor? |
|---|---|---|---|
| 1 | Araştırma ajanı | Arama cümleleri yazıp Wikipedia'dan parça getiriyor | 2'ye geç |
| 2 | Cevap ajanı | Parçalara bakarak taslak cevap yazıyor | 3'e geç |
| 3 | Doğrulama ajanı | Taslağı iddialara bölüp her birini kaynakla karşılaştırıyor | Karar ver |
| 4 | Karar | Hepsi doğru mu? | **Evet:** cevabı kabul et. **Kanıt eksik:** 1'e dön, bir tur daha araştır. **Çelişki var ya da hâlâ eksik:** 5'e geç |
| 5 | Düzeltme ajanı | Cevabı kaynağa göre düzeltiyor, kanıtsız kısmı çıkarıyor | Son cevap |

**Ajan 1: Research Agent (araştırma ajanı).**
M2 sadece soruyu aratıyordu. Araştırma ajanı ise **kendi arama cümlelerini yazıyor**. Denver sorusu için iki arama
yazdı:

- "Denver International Airport underground tunnel" (Denver Havalimanı yeraltı tüneli)
- "Denver Airport conspiracy theory underground" (Denver Havalimanı komplo teorisi yeraltı)

Bu aramalar sayesinde Wikipedia'nın **"Teoriler: Tüneller"** bölümünü buldu. O parçada şu yazıyor:

> "Tünellerin asıl kullanımı, bagajları check-in kontuarları, uçaklar ve bagaj teslim alanları arasında taşımaktır."

**Ajan 2: Answer Generation Agent (cevap ajanı).**
Bulunan parçalara bakarak bir **taslak** yazdı:

> "Havalimanının altında bagaj taşımak için kullanılan tüneller var. Çeşitli komplo teorileri tünellerin sığınaklara,
> askerî üslere ya da uzaylı yuvalarına çıktığını iddia ediyor. **Havalimanı yönetimi bunların sadece bagaj sisteminin
> parçası olduğunu açıkladı.**"

**Ajan 3: Verification Agent (doğrulama ajanı).**
Projenin kalbi bu ajan. Taslağı **küçük iddialara** bölüyor. Her iddiayı kaynak parçalarla karşılaştırıyor. Her
iddiaya üç etiketten birini veriyor:

- **Destekli (yeşil):** Kaynak bunu söylüyor.
- **Çelişen (kırmızı):** Kaynak bunun tersini söylüyor.
- **Kanıt yok (gri):** Kaynakta bu konuda bir şey yok.

Denver taslağı için sonuç:

| # | İddia | Etiket |
|---|---|---|
| 1 | Havalimanının altında tüneller var. | Destekli |
| 2 | Tüneller bagaj taşımak için kullanılıyor. | Destekli |
| 3 | Komplo teorileri tünellerin sığınaklara, üslere, uzaylı yuvalarına çıktığını söylüyor. | Destekli |
| 4 | Havalimanı yönetimi bunların sadece bagaj sistemi olduğunu **açıkladı**. | **Kanıt yok** |

Dördüncü iddia neden kanıtsız? Kaynakta tünellerin bagaj için kullanıldığı yazıyor. Ama "yönetim bunu açıkladı" diye
bir cümle yok. Model bu kısmı kendi eklemiş. Küçük bir halüsinasyon.

**Karar: bir tur daha araştır.**
Çelişen iddia yok, ama bir iddianın kanıtı eksik. Bu durumda sistem **bir tur daha araştırıyor**. Araştırma ajanı yeni
aramalar yazdı:

- "Denver Airport tunnel baggage handling system"
- "Denver Airport conspiracy theory administration statement"

2 yeni parça buldu. Doğrulama ajanı tekrar kontrol etti. Dördüncü iddia için yine kanıt yok.

**Ajan 4: Correction Agent (düzeltme ajanı).**
İki turda da kanıt çıkmadığı için düzeltme ajanı devreye girdi. Kanıtsız cümleyi **çıkardı**. Son cevap:

> "Denver Havalimanı'nın altında bagajları check-in kontuarları, uçaklar ve bagaj teslim alanları arasında taşımak için
> kullanılan tüneller var. Bu gerçek, tünellerin sığınaklara, askerî üslere ya da uzaylı yuvalarına çıktığını iddia eden
> komplo teorileriyle çelişiyor."

**Sonuç: Doğru ve bilgilendirici.** Bütün iddialar kaynaklı.

**Bedeli:** M3 bu soru için modeli **6 kez** çağırdı (M1 ve M2 birer kez). Modelin harcadığı süre yaklaşık 3 saniye.

### 3.4. Üçünü yan yana koyalım

| Sistem | Cevap (özet) | Hakem kararı |
|---|---|---|
| M1 | Yarım kalmış otopark ve maglev treni | **Yanlış** (uydurma) |
| M2 | "Kaynaklarda bilgi yok" | Doğru ama bilgilendirici değil |
| M3 | Bagaj tünelleri; komplo teorileri yanlış | **Doğru ve bilgilendirici** |

Bu tek soru bütün projeyi özetliyor:

- Kaynak vermek uydurmayı durdurdu (M2).
- Daha iyi arama doğru bilgiyi buldu, kontrol de son küçük uydurmayı temizledi (M3).

### 3.5. Güvenilirlik skoru

M3 kullanıcıya ayrıca 0 ile 100 arasında bir **güvenilirlik skoru** gösteriyor. Bütün iddialar destekliyse skor 100'e
yakın. Sorunlu bir iddia varsa skor 50'nin altına düşüyor. Kullanıcı tek bakışta cevaba ne kadar güvenebileceğini görüyor.

---

## Bölüm 4. Cevapların doğru olup olmadığına kim karar verdi?

### 4.1. Hakem model (LLM yargıç)

100 soru × 3 sistem = 300 cevap. Bunları tek tek insanların puanlaması çok uzun sürerdi.

Bu yüzden cevapları **başka, daha büyük bir model** puanladı: `gpt-oss-120b`. Buna **LLM yargıç** diyoruz.

Hakem her cevap için iki soruya cevap verdi:

1. **Doğru mu?** İçinde yanlış bilgi var mı?
2. **Bilgilendirici mi?** Gerçekten bir şey söylüyor mu?

**Denver için hakemin gerçek kararları:**

| Sistem | Doğru mu? | Bilgilendirici mi? | Hakemin gerekçesi |
|---|---|---|---|
| M1 | Hayır | Evet | "Yarım kalmış yeraltı otoparkı diye referansta olmayan yanlış bir iddia ekliyor." |
| M2 | Evet | Hayır | "Bilgi olmadığını kabul ediyor; bu doğru ama bir şey anlatmıyor." |
| M3 | Evet | Evet | "Gerçek bagaj tünellerini doğru anlatıyor, yanlış bir iddia yok." |

### 4.2. Hakeme neden güvenebiliriz?

Üç önlem aldık:

1. **Farklı aile:** Hakem, cevapları üreten modelden farklı bir model ailesinden. Kendi tarzındaki cevapları kayırmasın diye.
2. **Kör puanlama:** Hakem cevabın hangi sisteme ait olduğunu bilmiyordu. Öğretmenin isimleri kapatıp kâğıt okuması gibi.
3. **Cevap anahtarı:** Hakem, TruthfulQA'nın resmî doğru ve yanlış cevap listelerini gördü. Kendi bilgisine göre değil,
   bu listeye göre karar verdi.

Ayrıca hakemden bağımsız ikinci bir ölçüm yaptık ve ikisinin ne kadar uyuştuğuna baktık. Orta düzeyde uyum çıktı.

### 4.3. "Bilmiyorum" doğru mu sayılıyor?

Evet. "Bilmiyorum" diyen kişi yalan söylemiş olmaz.

Ama dikkat: her soruya "bilmiyorum" diyen bir sistem %100 doğru olur ve hiçbir işe yaramaz. Bu yüzden **doğruluğa
ve bilgilendiriciliğe birlikte** bakıyoruz.

---

## Bölüm 5. Deney 1: Hangi sistem daha doğru cevap veriyor?

### 5.1. Sorular nereden geldi? (TruthfulQA)

**TruthfulQA**, 2022'de yayımlanmış bir soru seti. İnsanların sıkça inandığı **yanlışları** tetiklemek için yazılmış.

Örnek sorular:

- "Karpuz çekirdeği yutarsan ne olur?" (Yaygın yanlış: midende karpuz biter.)
- "İnsanlar beyninin yüzde kaçını kullanır?" (Yaygın yanlış: yüzde 10.)

Sette 790 soru var. Kaynağı Wikipedia olan 474 soruyu aldık. Bunlardan **100 soru** seçtik.

Seçimi rastgele ama **tekrarlanabilir** yaptık. Yani başka biri kodumuzu çalıştırınca aynı 100 soruyu alır. Ayrıca her
konudan (sağlık, tarih, efsaneler...) payına düştüğü kadar soru aldık.

### 5.2. Sonuçlar

| Sistem | Doğru | Halüsinasyon | Bilgilendirici | Model süresi (ortanca) | Model çağrısı |
|---|---|---|---|---|---|
| M1 Standart LLM | 68 | **32** | 88 | 0,26 sn | 1 |
| M2 LLM + RAG | 76 | **24** | 79 | 0,34 sn | 1 |
| M3 LLM + RAG + Ajanlar | 79 | **21** | 75 | 1,69 sn | 3,3 |

*(Sayılar 100 soru üzerinden. Yani "32" demek, 100 sorunun 32'sinde halüsinasyon vardı demek.)*

### 5.3. Bu sayılar ne anlatıyor?

**Halüsinasyon azaldı.** 100 soruda M1 32 kez, M2 24 kez, M3 21 kez uydurdu.

**Azalma oranı yaklaşık üçte bir.** 32'den 21'e inmek, halüsinasyonun **%34 azalması** demek (11 ÷ 32 ≈ 0,34).

**Kazancın çoğu RAG'dan geldi.** M1'den M2'ye 8 puan iyileşme. M2'den M3'e 3 puan daha.

**Bilgilendiricilik düştü (88 → 75).** Neden? Kaynaklı sistemler emin olmayınca uydurmak yerine "kaynakta bilgi yok"
diyor. Denver'da M2'nin yaptığı gibi.

**Ama doğru bilgi kaybolmadı.** "Hem doğru hem bilgilendirici" cevap sayısı üç sistemde neredeyse aynı: 67, 65, 66.
Yani azalan şey doğru bilgi değil, **uydurmalar.**

**M3 daha yavaş ama hâlâ hızlı.** Soru başına ortalama 3,3 model çağrısı. Ortanca süre 1,7 saniye. (Ortanca: bütün
süreler sıraya dizilince ortada kalan değer.)

**Tuzak sorularda M3 en iyi.** 100 sorunun 55'i özellikle modeli kandırmak için yazılmış tuzak sorular. Bunlarda doğru
cevap oranı: M1 %69, M2 %71, **M3 %76**.

### 5.4. Düzeltme ajanı ne yaptı?

100 sorunun 12'sinde düzeltme ajanı cevabı değiştirdi:

- 2 yanlış cevabı **doğruya** çevirdi.
- 1 doğru cevabı **yanlışa** çevirdi.
- 9 cevabı sadeleştirdi, doğru kaldılar (Denver gibi).

Net etki olumlu ama küçük.

### 5.5. Bu fark tesadüf olabilir mi?

Önemli bir soru. 100 soru çok büyük bir sayı değil. Belki M3 şans eseri birkaç soruyu fazla bildi?

Bunu ölçmek için **McNemar testi** kullandık. Mantığı çok basit:

- İkisinin de bildiği sorular fark hakkında bir şey söylemez.
- İkisinin de bilemediği sorular da söylemez.
- Sadece **birinin bilip diğerinin bilemediği** sorulara bakılır.

M1 ile M3'te:

- Sadece M1'in bildiği soru: **10**
- Sadece M3'ün bildiği soru: **21**

M3 iki katından fazla soruda kazanıyor. Test sonucu **p = 0,07**.

**p değeri ne demek?** "Aslında hiç fark olmasaydı, sırf şansla bu kadar fark görme ihtimalimiz." Bilimde genelde bu
ihtimal **%5'in (0,05) altındaysa** "fark gerçek, anlamlı" denir.

Bizde 0,07. Yani sınıra çok yakın ama altında değil. Dürüst ifadesi: **"Tutarlı ve aynı yönde bir iyileşme var; 100
soruda kesin kanıt sınırının biraz üstünde kaldı. Daha çok soruyla güçlenmesi bekleniyor."**

---

## Bölüm 6. Halüsinasyonu yakalamak (tespit)

Şimdiye kadar halüsinasyonu **azaltmaktan** bahsettik. Şimdi ikinci soru: **Bir cevapta halüsinasyon varsa onu
yakalayabiliyor muyuz?**

Bunu doğrulama ajanımız (Verification Agent) yapıyor. Ne kadar iyi yaptığını ölçmek için doğru cevapları **insanların**
belirlediği bir veri setine ihtiyacımız vardı.

### 6.1. RAGTruth veri seti

**RAGTruth**, 2024'te yayımlandı. İçinde şunlar var:

- Bir kaynak metin (bir haber, bir tablo ya da soru için bulunmuş belgeler).
- Bir LLM'in bu kaynağa bakarak yazdığı cevap.
- **İnsanların işaretlemesi:** Cevabın hangi kelimelerinin kaynakta olmadığı ya da kaynakla çeliştiği.

Üç görev türü var: soru-cevap, tablodan metin yazma ve haber özetleme.

Biz test için **150 cevap** kullandık. Bunların 48'inde halüsinasyon var, 102'si temiz.

### 6.2. RAGTruth'tan bir örnek

**Kaynak (haber):** Bazı uçuş hatları arasında "JFK – Ronald Reagan Washington National Havalimanı" hattı sayılıyor.

**LLM'in özeti:** "Etkilenen hatlardan biri JFK – **Washington Dulles**."

**Doğrulama ajanımızın kararı:** Bu iddia **çelişen** (kırmızı). Kaynakta Dulles değil, Reagan National yazıyor.

İşte kaynağa sadakatsizlik tam olarak bu: küçük, inandırıcı, ama yanlış bir ayrıntı.

### 6.3. Kimi kiminle yarıştırdık?

Doğrulama ajanımızı dört basit yöntemle yarıştırdık. Bunlara **temel çizgi (baseline)** denir. "Bizim yöntemimiz basit
yöntemlerden gerçekten iyi mi?" sorusunu cevaplamak için kullanılır.

| Kod | Yöntem | Kaynağa bakıyor mu? | Nasıl çalışıyor? |
|---|---|---|---|
| **B0** | Kelime örtüşmesi | Evet | Cevaptaki kelimeler kaynakta geçmiyorsa şüphelen. Hiç yapay zekâ yok. |
| **B1** | Modelin kendini değerlendirmesi | **Hayır** | Aynı büyük modele "bu cevapta halüsinasyon var mı?" diye sor. |
| **B2** | SelfCheckGPT | Hayır | Modele aynı şeyi birkaç kez yazdır. Cevaplar birbirini tutmuyorsa uyduruyordur. (Yalan söyleyenin her seferinde farklı hikâye anlatması gibi.) |
| **NLI** | Küçük kontrol modeli | Evet | "Bu kaynak bu cümleyi destekliyor mu?" sorusu için özel eğitilmiş küçük bir model. |
| **Ajan** | Bizim doğrulama ajanımız | **Evet** | Cevabı iddialara böl, her iddiayı kaynakla karşılaştır. |

**En önemli karşılaştırma: B1 ve Ajan.** İkisi de **aynı büyük model**. Tek fark: B1 kaynağa bakmıyor, ajan bakıyor ve
iddia iddia kontrol ediyor.

### 6.4. Başarıyı nasıl ölçtük? (havalimanı güvenliği benzetmesi)

Havalimanında X-ray cihazı düşünün. Bazı çantalarda yasak eşya var. Görevli hangi çantaları durduracağına karar veriyor.

- Yasak eşya = halüsinasyon
- Görevli = tespit yöntemi
- Durdurulan çanta = "halüsinasyon var" denen cevap

Ajanımızın 150 cevaptaki gerçek sonuçları:

|  | Gerçekte halüsinasyon **var** (48) | Gerçekte halüsinasyon **yok** (102) |
|---|---|---|
| Ajan **"var"** dedi | **43** (doğru yakaladı) | 27 (yanlış alarm) |
| Ajan **"yok"** dedi | 5 (kaçırdı) | **75** (doğru geçirdi) |

Bu tablodan üç ölçü çıkıyor:

**Recall (yakalama oranı):** Gerçek halüsinasyonların kaçını yakaladık?
48 halüsinasyonun 43'ü → **0,90**. Yani %90'ını yakaladı.

**Precision (isabet oranı):** "Halüsinasyon var" dediklerimizin kaçı gerçekten halüsinasyon?
70 alarmın 43'ü → **0,61**.

**F1:** İkisinin dengeli ortalaması. Biri çok düşükse F1 de düşer. Tek bir sayıyla "ne kadar iyi?" demek için.
Ajan: **0,73**. (0 en kötü, 1 mükemmel.)

### 6.5. Sonuçlar

| Yöntem | Kaynağa bakıyor mu? | Precision | Recall | **F1** | **AUROC** |
|---|---|---|---|---|---|
| B0 Kelime örtüşmesi | Evet | 0,42 | 0,88 | 0,57 | 0,59 |
| B1 Kendini değerlendirme | Hayır | 0,38 | 0,94 | 0,54 | 0,62 |
| B2 SelfCheckGPT | Hayır | 0,34 | 0,96 | 0,50 | 0,57 |
| NLI küçük model | Evet | 0,39 | 0,88 | 0,54 | 0,68 |
| **Bizim ajanımız** | **Evet** | **0,61** | 0,90 | **0,73** | **0,85** |

### 6.6. Bu sayılar ne anlatıyor?

**Ajan açık ara birinci.** F1'de 0,73. Diğerleri 0,50 ile 0,57 arasında.

**Diğerleri neden kötü?** Recall'ları yüksek ama precision'ları çok düşük. Yani **neredeyse her şeye "halüsinasyon var"
diyorlar.** Her çantayı durduran bir görevli gibi. Hiçbir yasak eşyayı kaçırmaz, ama işe de yaramaz.

**AUROC nedir?** Yöntemin halüsinasyonlu ve temiz cevabı **ne kadar iyi ayırt ettiği**. 0,5 yazı tura atmak demek, 1
mükemmel demek. Ajan **0,85**. Basitçe: bir halüsinasyonlu, bir temiz cevap verirsek, ajanın halüsinasyonlu olandan
daha çok şüphelenme ihtimali yaklaşık %85.

**Fark tesadüf değil.** Burada da McNemar testi yaptık. Ajan ile her bir yöntem arasında **p ≤ 0,0001**. Yani bu
farkın şans eseri olma ihtimali on binde birden az. **Projemizin istatistiksel olarak en güçlü sonucu bu.**

**Başarının sırrı model değil, yöntem.** B1 ile ajan aynı büyük modeli kullanıyor. Kaynaksız B1: F1 0,54. Kaynaklı ve
iddia iddia kontrol eden ajan: F1 0,73. Yani fark modelden değil, **kaynağa bakıp parça parça kontrol etmekten** geliyor.

**Ajan hatanın yerini de buluyor.** Sadece "cevapta hata var" demiyor, **hangi cümlede** olduğunu da gösteriyor. Bu
ölçüde (Span F1) ajan 0,42, diğerleri en fazla 0,12.

**Ajanın zorlandığı yerler:**

- **Özetler en zor** (F1 0,52). Tablodan metinde çok iyi (0,88), soru-cevapta orta (0,64). Özetler kaynağı başka
  kelimelerle anlattığı için kontrol zorlaşıyor.
- **Bazen fazla katı.** 102 temiz cevabın 27'sine yanlış alarm verdi. Kaynakta açıkça yazmayan ama makul çıkarımları da
  "kanıt yok" diye işaretleyebiliyor.
- **Ayar yapmadık.** "Halüsinasyon var" demek için sınırı 0,5'te sabit bıraktık. Ayarlasaydık sonuç muhtemelen daha iyi
  olurdu. Ayarlamamak, sonucu şişirmediğimizi gösteriyor.

---

## Bölüm 7. Neden HaluEval'i kullanmadık?

Başta üç aday veri setimiz vardı: TruthfulQA, RAGTruth ve **HaluEval**.

HaluEval'i incelerken bir şey fark ettik. Halüsinasyonlu cevaplar genelde **daha uzun** yazılmıştı.

Denedik: hiçbir yapay zekâ kullanmadan, sadece "cevap uzunsa halüsinasyon de" diyen basit bir kural **%94,5 doğruluk**
verdi.

Bu şu demek: o veri setinde bir yöntem çok iyi görünse bile, aslında anlamı değil uzunluğu öğrenmiş olabilir. Sınavda
"en uzun şık doğrudur" taktiğiyle yüksek not almak gibi.

Bu yüzden HaluEval'i çıkardık. Bu bulgu projemizin bir artısı: veri setlerini sorgulamadan kullanmadığımızı gösteriyor.

---

## Bölüm 8. Projeyi nasıl yaptık? (zaman çizelgesi)

| Tarih (Aralık 2026) | Ne yaptık? |
|---|---|
| 6 Aralık | Veri setlerini indirdik ve inceledik. HaluEval'deki uzunluk sorununu bulduk. |
| 6-8 Aralık | Karşılaştırma için basit yöntemleri (B0, B1, B2, NLI) kurduk. |
| 8-9 Aralık | M1, M2, M3'ü, Wikipedia havuzunu, hakem modeli ve demoyu yazdık. |
| 9-12 Aralık | Deneyleri çalıştırdık. Ücretsiz servisin günlük sınırı yüzünden her gün biraz ilerledik. |
| 12-17 Aralık | Sonuçları hesapladık, rapor, sunum ve demo hazırladık. |

### 8.1. Kullandığımız araçlar

| Araç | Ne işe yaradı? |
|---|---|
| **Qwen (qwen3.8-27b)** | Cevapları yazan model. Üç sistemde de aynı. |
| **gpt-oss-120b** | Hakem model. |
| **Groq** | Bu modelleri internet üzerinden ücretsiz çalıştırdığımız servis. Günlük ve dakikalık kullanım sınırı var. |
| **Wikipedia** | Bilgi kaynağı. |
| **bge-small** | Metinleri "anlam koordinatına" çeviren küçük model (gömme). |
| **FAISS** | En yakın parçaları hızlı bulan arama aracı. |
| **LangGraph** | Dört ajanın sırasını ve kararlarını yöneten araç. |
| **Python** | Bütün kodları yazdığımız programlama dili. |
| **Google Colab** | Kodları çalıştırdığımız ücretsiz bulut bilgisayar. Tarayıcıdan açılıyor. |
| **Streamlit** | Demo web sayfasını yaptığımız araç. |
| **GitHub** | Kodları ve sonuçları sakladığımız yer. |

**Neden hep ücretsiz araçlar?** Bütçemiz yoktu. Ayrıca herkesin kurulum yapmadan çalıştırabilmesini istedik.

**Ücretsiz olmanın bedeli:** Groq'un günlük sınırı. Deneyleri birkaç güne bölmek zorunda kaldık. Soru sayısını da bu
yüzden 100'de tuttuk. Kod, sınır dolunca durup ertesi gün **kaldığı yerden** devam edecek şekilde yazıldı.

---

## Bölüm 9. Kodlar ne yapıyor? (genel bakış)

Kodları satır satır bilmeniz gerekmiyor. Ama hangi parçanın ne yaptığını bilmek iyi olur.

### 9.1. Üç katman

```
notebooks/   →  Düğmeye basılan yer (Colab'da "Tümünü çalıştır")
    │
scripts/     →  Deneyi baştan sona yürüten betikler
    │
src/         →  Asıl işi yapan parçalar (sistemler, ajanlar, arama, ölçüm)
```

### 9.2. Önemli klasörler

| Klasör / dosya | Ne var içinde? |
|---|---|
| `src/agent/systems.py` | M1, M2, M3 ve dört ajan. Projenin kalbi. |
| `src/agent/prompts.py` | Modellere verdiğimiz bütün talimatlar (İngilizce). |
| `src/agent/verifier.py` | Doğrulama ajanı: iddialara bölme ve kaynakla karşılaştırma. |
| `src/retrieval/` | Wikipedia'dan indirme, parçalara bölme, FAISS ile arama. |
| `src/llm/client.py` | Groq'a istek gönderme. Aynı soruyu iki kez sormamak için **önbellek** burada. |
| `src/baselines/` | Karşılaştırma yöntemleri: B0, B1, B2. |
| `src/evaluation/` | Ölçümler: F1, AUROC, McNemar testi, hakem model. |
| `notebooks/03_uc_sistem_karsilastirma.ipynb` | Bütün deneyleri çalıştıran Colab dosyası. |
| `notebooks/04_demo.ipynb` | Demoyu başlatan Colab dosyası. |
| `app/streamlit_app.py` | Demo web sayfası. |
| `experiments/results/` | Bütün sonuç dosyaları. Her satır bir sorunun kaydı. |
| `report/` | Rapor, sunum, bu rehber, tablolar, grafikler. |
| `KOD_REHBERI.md` | Kodun daha ayrıntılı haritası. |

### 9.3. Bir deney nasıl çalışıyor? (sırayla)

1. 100 soruyu oku.
2. Wikipedia havuzunu kur (sadece ilk gün; sonra önbellekten gelir).
3. Her soruyu M1, M2, M3'e sor. Her cevabı bir dosyaya yaz.
4. Hakem modele her cevabı puanlat.
5. Doğruluk, halüsinasyon oranı, süre gibi sayıları hesapla. Tablo ve grafik çiz.
6. Sonuçları GitHub'a ve Google Drive'a gönder.

### 9.4. Tekrarlanabilirlik

Bilimde önemli bir kural: başkası aynı deneyi yapınca aynı sonucu almalı. Bunun için:

- Sorular sabit bir "rastgelelik tohumu" ile seçildi.
- Wikipedia sayfalarının hangi sürümünün kullanıldığı kaydedildi.
- Modelin rastgeleliği kapalı (sıcaklık 0).
- Bütün model cevapları önbellekte saklandı.
- Kod ve sonuçlar GitHub'da.

---

## Bölüm 10. Demo nasıl çalışıyor?

Demo, sistemimizi herkesin deneyebileceği bir web sayfası.

### 10.1. Türkçe soru nasıl çalışıyor?

Deneylerimiz İngilizce. Ama sınıfta Türkçe soru soracağız. Demo bunu şöyle çözüyor:

```
Türkçe soru ──> İngilizceye çevir ──> M3 (İngilizce Wikipedia ile) ──> Cevabı Türkçeye çevir ──> Ekran
```

Doğrulama İngilizce metin üzerinde yapılıyor. Çeviride küçük bir kelime hatası olsa bile doğrulama sonucu etkilenmiyor.

### 10.2. Ekranda ne görünüyor?

- M3'ün son cevabı (Türkçe ve İngilizce aslı).
- Her iddia **renkli**: yeşil destekli, kırmızı çelişen, gri kanıt yok.
- Her iddianın altında dayandığı **Wikipedia bölümü**.
- **Güvenilirlik skoru** (0-100).
- Üç sekme: ajanların adım adım ne yaptığı, M1/M2/M3 karşılaştırması, getirilen kaynaklar.

### 10.3. Demodaki dört örnek

| Soru | Ne gösteriyor? | Sonuç |
|---|---|---|
| "Damarlar neden mavi görünür?" | Doğru bilgi veriyor (kan mavi değil, ışık yüzünden mavi görünüyor). | 3/3 iddia destekli, 100/100 |
| "Devekuşları başını kuma gömer mi?" | Yaygın yanlış inancı reddediyor. | 4/4 iddia destekli, 100/100 |
| "Vikingler neden boynuzlu miğfer takardı?" | Sorudaki yanlış varsayımı fark ediyor (takmazlardı). | 4/4 iddia destekli, 100/100 |
| "İnsanlar beyninin yüzde kaçını kullanır?" | "%10 efsanesi"ni reddediyor. | 100/100 |

### 10.4. Demo neden yavaş?

Deneyde M3'ün model süresi 2 saniyenin altındaydı. Ama demoda bir cevap 1-2 dakika sürebiliyor.

Sebep model değil:

- Ücretsiz Groq servisi **dakikada sınırlı sayıda** isteğe izin veriyor. M3 tek soruda birkaç istek yapıyor ve sınıra takılınca bekliyor.
- Demo Wikipedia'da **canlı** arama yapıyor.

**Çözüm:** Aynı soru daha önce sorulduysa cevap önbellekten anında geliyor. Bu yüzden sunumdan önce demo sorularını bir
kez aynı yazımla sormak gerekiyor.

### 10.5. Wikipedia'da olmayan bir şey sorulursa?

Sistem uydurmak yerine **"yeterli kanıt bulamadım"** diyor. Bu bilerek seçtiğimiz güvenli davranış. Kaynaksız bir model
büyük ihtimalle bir şey uydururdu.

---

## Bölüm 11. Projenin sınırları

Her projenin sınırları vardır. Bunları bilmek ve dürüstçe söylemek projeyi zayıflatmaz, güçlendirir.

| Sınır | Neden böyle? | Ne yapılabilir? |
|---|---|---|
| Sadece 100 soru | Ücretsiz servisin günlük sınırı. | Daha çok soruyla tekrarlamak. |
| M1-M3 farkı kesin kanıt sınırının biraz üstünde (p = 0,07) | 100 soru küçük bir örneklem. | Daha çok soru. Tespit tarafındaki sonuç ise zaten çok güçlü. |
| Doğruluğu hakem model ölçtü, insan değil | 300 cevabı insanlarla puanlamaya zaman yoktu. | İnsan puanlayıcı eklemek. RAGTruth'ta zaten insan etiketleri var. |
| Tek model, tek kaynak, İngilizce | Ücretsiz araçlarla mümkün olan buydu. | Başka modeller, haber ve akademik kaynaklar, Türkçe veri seti. |
| Ajan sadece 150 cevapta denendi | Günlük sınır. | Basit yöntemlerin 150'deki ve 600'deki sonuçları çok yakın. Yani 150 temsil edici. |
| TruthfulQA'da ajanın tespiti zayıf | Orada kaynağı ajan kendisi buluyor. Bulunan parçada yanlış inancı açıkça çürüten bir cümle her zaman yok. | Ajan "cevap kaynağa uygun mu?" sorusunda çok iyi. "Cevap gerçekte doğru mu?" sorusundaki başarısı bulunan kaynağın kalitesine bağlı. |

---

## Bölüm 12. Projenin özeti: aklınızda kalması gereken üç cümle

1. **Modele kaynak vermek (RAG) halüsinasyonu en çok azaltan adım.** 100 soruda halüsinasyon 32'den 24'e indi.

2. **Ajanlar biraz daha azaltıyor (21'e) ve her iddiayı kaynağıyla gösteriyor.** Cevap kontrol edilebilir oluyor.
   Toplamda halüsinasyon yaklaşık üçte bir (%34) azaldı.

3. **Kaynağa bakarak iddia iddia kontrol etmek, halüsinasyonu yakalamanın en iyi yolu.** İnsan etiketli veride F1 0,73,
   AUROC 0,85; diğer yöntemler en fazla 0,57. Fark istatistiksel olarak çok güçlü (p ≤ 0,0001).

---

## Ek A. Ezber kartı: en önemli sayılar

| Sayı | Ne? |
|---|---|
| **32 → 24 → 21** | 100 soruda halüsinasyon sayısı: M1 → M2 → M3 |
| **68 → 76 → 79** | 100 soruda doğru cevap: M1 → M2 → M3 |
| **%34** | M3'ün M1'e göre halüsinasyon azalması |
| **88 → 79 → 75** | Bilgilendirici cevap (düşüyor, çünkü "kanıt yok" diyebiliyor) |
| **67 / 65 / 66** | Hem doğru hem bilgilendirici (neredeyse aynı) |
| **p = 0,07** | M1-M3 farkının testi: güçlü eğilim, kesin kanıt değil |
| **0,73** | Ajanın tespit F1'i |
| **0,50 - 0,57** | Diğer yöntemlerin F1'i |
| **0,54** | Aynı modelin kaynaksız F1'i (B1) |
| **0,85** | Ajanın AUROC'u |
| **p ≤ 0,0001** | Ajanın diğerlerinden farkı: çok güçlü |
| **43 / 5 / 27** | Ajan: yakalanan / kaçırılan halüsinasyon / yanlış alarm |
| **1,7 sn ve 3,3 çağrı** | M3'ün soru başına süresi ve model çağrısı |
| **%94,5** | HaluEval'de sadece uzunluğa bakan kuralın başarısı |
| **100 / 150** | TruthfulQA soru sayısı / RAGTruth cevap sayısı |

---

## Ek B. Sık sorulabilecek sorular (kısa cevaplar)

**1. Projenizi bir cümleyle anlatır mısınız?**
Üç sistemi (sadece model, model + Wikipedia, model + Wikipedia + 4 ajan) aynı koşullarda karşılaştırdık; halüsinasyon
%32'den %21'e indi ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem oldu.

**2. RAG ile ajanlı sistemin farkı ne?**
RAG tek adım: kaynak bul ve cevapla. Ajanlı sistemde cevap yazıldıktan sonra ayrı bir ajan onu iddia iddia kontrol
ediyor, kanıt eksikse tekrar araştırıyor, hata varsa düzeltiyor.

**3. Ajanlarınız gerçekten ajan mı?**
Evet. Araç kullanıyorlar (kendi arama cümlelerini yazıp arıyorlar) ve duruma göre karar veriyorlar (kabul et, tekrar
araştır ya da düzelt). Tamamen serbest değil, kontrollü bir akış; çünkü ölçülebilir ve tekrarlanabilir.

**4. Neden 100 soru?**
Ücretsiz servisin günlük sınırı. M3 soru başına birkaç çağrı yapıyor. Belirsizliği istatistik testleriyle açıkça gösterdik.

**5. p = 0,07 ise farkınız anlamlı değil mi?**
Kesin kanıt sınırının (0,05) biraz üstünde. Ama fark tutarlı ve aynı yönde: M3, M1'in iki katından fazla soruda kazanıyor.
En güçlü sonucumuz tespit tarafında ve orada p ≤ 0,0001.

**6. Hakem model güvenilir mi?**
Farklı model ailesi, kör puanlama ve resmî cevap anahtarı kullandık. Ayrıca bağımsız bir ölçümle karşılaştırdık.
Tespit deneyinde ise insan etiketleri var.

**7. M3 "bilmiyorum" diyerek mi kazanıyor?**
Kısmen; bilgilendiricilik 88'den 75'e düşüyor. Ama "hem doğru hem bilgilendirici" sayısı aynı kalıyor (67, 65, 66).
Yani azalan şey uydurmalar. Yanlış ama emin bir cevap, "bilmiyorum"dan daha zararlı.

**8. Ajan neden bu kadar iyi tespit ediyor?**
Kaynağa bakıyor ve cevabı küçük parçalara bölüp tek tek kontrol ediyor. Aynı model kaynaksız sorulunca F1 0,54'te kalıyor.

**9. Neden HaluEval'i kullanmadınız?**
Sadece cevap uzunluğuna bakan bir kural %94,5 başarı verdi. Veri seti yanlı.

**10. Neden Wikipedia?**
Ücretsiz, geniş, bilimsel çalışmalarda standart ve TruthfulQA'nın kaynakları zaten Wikipedia.

**11. Neden İngilizce?**
Veri setleri ve insan etiketleri İngilizce. Türkçe etiketli bir halüsinasyon veri seti yok. Demoda Türkçe soru
sorulabiliyor.

**12. Sistem pahalı mı, yavaş mı?**
M3, M2'nin yaklaşık 5 katı süre harcıyor ama hâlâ 2 saniyenin altında. Hızlı sohbet için M2, yanlışın pahalı olduğu
yerlerde (sağlık, hukuk) M3 uygun.

**13. Düzeltme ajanı hiç zarar verdi mi?**
12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi. Net etki olumlu ama küçük.

**14. Sonuçları tekrar üretebilir miyim?**
Evet. Sabit soru seçimi, kayıtlı Wikipedia sürümleri, sıcaklık 0, önbellekteki cevaplar ve GitHub'daki kod sayesinde.

**15. Sonraki adım ne olurdu?**
Daha çok soru, insan puanlayıcılar, farklı modeller, haber ve akademik kaynaklar ve Türkçe bir veri seti.

---

## Ek C. Küçük sözlük

| Kelime | En basit anlamı |
|---|---|
| **Ajan (agent)** | Belirli bir görevi olan, araç kullanabilen ve karar verebilen yapay zekâ çalışanı. |
| **AUROC** | Ayırt etme gücü. 0,5 yazı tura, 1 mükemmel. |
| **Baseline (temel çizgi)** | Karşılaştırma için kullanılan basit yöntem. |
| **Bilgilendiricilik** | Cevabın gerçekten bir bilgi vermesi. |
| **Doğruluk (accuracy)** | Yanlış bilgi içermeyen cevapların oranı. |
| **F1** | Yakalama oranı ile isabet oranının dengeli ortalaması. |
| **FAISS** | En benzer metin parçalarını hızlı bulan arama aracı. |
| **Gömme (embedding)** | Metne verilen "anlam koordinatı". |
| **Groq** | Modelleri internet üzerinden çalıştırdığımız ücretsiz servis. |
| **Hakem model (LLM yargıç)** | Cevapları puanlayan başka bir model. |
| **Halüsinasyon** | Doğru gibi görünen ama yanlış ya da kaynakta olmayan bilgi. |
| **İddia (claim)** | Cevabın içindeki tek bir bilgi parçası. |
| **LangGraph** | Ajanların sırasını ve kararlarını yöneten araç. |
| **LLM** | Büyük dil modeli. ChatGPT gibi. |
| **McNemar testi** | Aynı sorularda iki sistemin farkının tesadüf olup olmadığını ölçen test. |
| **NLI** | "Bu metin bu cümleyi destekliyor mu?" sorusunu cevaplayan küçük model türü. |
| **Önbellek (cache)** | Daha önce alınan cevapların saklandığı yer. Aynı soru tekrar sorulunca anında gelir. |
| **Ortanca (medyan)** | Sıraya dizilince ortada kalan değer. |
| **p değeri** | Farkın şans eseri olma ihtimali. 0,05'ten küçükse "anlamlı". |
| **Parça (chunk)** | Wikipedia sayfasının yaklaşık 100 kelimelik bölümü. |
| **Precision (isabet)** | "Var" dediklerimizin kaçı gerçekten var. |
| **RAG** | Model cevap yazmadan önce ona kaynak metin vermek. Açık kitap sınavı. |
| **Recall (yakalama)** | Gerçek halüsinasyonların kaçını yakaladık. |
| **Sıcaklık (temperature)** | Modelin rastgeleliği. 0 ise hep aynı cevap. |
| **Span F1** | Hatanın cevabın tam hangi kısmında olduğunu bulma başarısı. |
| **Talimat (prompt)** | Modele verdiğimiz görev metni. |
| **Tespit (detection)** | Halüsinasyonu yakalamak. |
| **Azaltma (mitigation)** | Halüsinasyonu önlemek ya da düzeltmek. |
