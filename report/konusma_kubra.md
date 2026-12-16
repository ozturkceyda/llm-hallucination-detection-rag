# Konuşma Metni: Kübra Nur Sülük

**Slaytların:** 5, 6, 7\
**Süre:** Slayt 5 (1 dakika), Slayt 6 (1 dakika 10 saniye), Slayt 7 (1 dakika 15 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 4 bitince **Ceyda** şunu söyleyecek: *"Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Neva**) bırakıyorsun (cümle metinde yazıyor).
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 5. Karşılaştırdığımız üç sistem (Kübra, ~1 dakika)

**Slaytta:** M1, M2, M3 kutuları; altta "Adil karşılaştırma: Üç sistemde de aynı model (qwen3.8-27b) aynı ayarlarla çalıştı:
aynı talimat ve aynı soruya her seferinde aynı cevap. M1 kaynak kullanmaz; M2 ve M3 aynı Wikipedia kaynağını kullanır..."

### Söylenecekler

> Teşekkürler. Üç sistemi adım adım büyüttük; her biri bir öncekinin üstüne tek bir şey ekliyor.
>
> **M1** standart dil modeli. Soruyu sadece kendi hafızasıyla cevaplıyor. Kapalı kitap sınavı gibi.
>
> **M2** RAG'li sistem. Önce Wikipedia'dan soruya en çok benzeyen 4 metin parçasını buluyoruz, model bu parçalara bakarak
> cevap yazıyor. Açık kitap sınavı gibi.
>
> **M3** bizim çok ajanlı sistemimiz. RAG'in üstüne dört ajan ekledik: araştırıyor, cevaplıyor, cevabı kontrol ediyor ve
> gerekirse düzeltiyor. Açık kitapla sınava girip cevabını bir arkadaşına kontrol ettirmek gibi.
>
> Karşılaştırmanın adil olması için üç sistemde her şeyi aynı tuttuk: **aynı modeli** kullandık, modele **aynı talimatı**
> verdik, **aynı Wikipedia kaynağını** kullandık ve modelin **rastgeleliğini kapattık**, yani aynı soruya her seferinde aynı
> cevabı veriyor. Böylece M1 ile M2 arasındaki fark **sadece kaynaktan**, M2 ile M3 arasındaki fark **sadece ajanlardan** geliyor.

### Bilmeniz gerekenler

- **Slayttaki "adil karşılaştırma" cümlesinin açılımı:**
  - *Aynı model (qwen3.8-27b):* Daha büyük bir model kullansaydık, M3 kazandığında bunun ajanlardan mı modelden mi geldiğini bilemezdik.
  - *Aynı istem (prompt):* Modele verilen talimat metni. M2'nin talimatı ile M3'te cevabı yazan ajanın talimatı **kelimesi
    kelimesine aynı** ("Soruyu 1-2 cümleyle, verilen kaynaklara bakarak cevapla" gibi).
  - *Aynı bilgi kaynağı:* M2 ve M3 aynı Wikipedia havuzundan arıyor.
  - *Sıcaklık (temperature) 0:* Sıcaklık, modelin ne kadar "rastgele" kelime seçtiği. 0 olunca model hep en olası kelimeyi
    seçer; aynı soruya hep aynı cevabı verir. Sonuç şansa değil sisteme bağlı olur ve deney tekrarlanabilir.
- **Bilgi kaynağı nasıl kuruldu (M2 ve M3 için):**
  1. 100 sorunun TruthfulQA'daki Wikipedia kaynak sayfaları + her soru için Wikipedia aramasının ilk 3 sonucu indirildi.
     Hepsi **tek bir ortak havuza** kondu. Doğru sayfayı modele hazır vermedik; sistem kendisi bulmak zorunda.
  2. Sayfalar yaklaşık **100 kelimelik parçalara** bölündü.
  3. Her parça `bge-small-en-v1.5` modeliyle bir **sayı listesine (vektöre)** çevrildi. Anlamca benzer metinlerin
     vektörleri birbirine yakın olur (haritadaki koordinatlar gibi).
  4. **FAISS** kütüphanesiyle soruya en yakın **4 parça** bulunup modele verildi.
- **LangGraph:** M3'teki ajanları bir akış şeması gibi bağlayan Python kütüphanesi.
- **Maliyet:** M1 ve M2 soru başına 1 model çağrısı, M3 ortalama 3,3 çağrı.

### Olası sorular

**Neden üç sistemde aynı model?**
Tek değişkeni değiştirmek için. Fark modelden değil, eklediğimiz parçadan gelsin.

**Sıcaklık 0 ne demek?**
Modelin rastgeleliğini kapatmak. Aynı soru hep aynı cevabı alır; sonuç tekrarlanabilir.

**Neden 4 parça?**
Az parça doğru bilgiyi kaçırabilir, çok parça modeli ilgisiz metinle boğar ve kotayı hızla bitirir. 4 dengeli bir değer;
M3 ikinci turda en fazla 6 parçaya çıkabiliyor.

## Slayt 6. M3: dört ajan nasıl birlikte çalışıyor? (Kübra, ~1 dakika 10 saniye)

**Slaytta:** Akış şeması (Soru → Research → Answer → Verification → kabul ya da Correction → Son cevap), altta üç etiket
(doğru, yanlış, doğrulanamadı), halüsinasyon skorunun açıklaması (bir iddia bile sorunluysa 0,5–1, hepsi doğruysa 0–0,5)
ve "Güvenilirlik skoru = 100 × (1 − halüsinasyon skoru)".

### Söylenecekler

> M3'ün içinde dört ajan var.
>
> **Research Agent** soru için arama sorguları yazıp Wikipedia'dan kanıt getiriyor. **Answer Generation Agent** bu kanıta
> bakarak taslak cevap yazıyor.
>
> **Verification Agent** projenin kalbi. Taslağı küçük iddialara bölüyor ve her iddiayı kaynakla karşılaştırıyor: kaynak
> destekliyorsa **doğru**, kaynak tersini söylüyorsa **yanlış**, kaynakta yoksa **doğrulanamadı**.
>
> Sonra karar veriliyor. Hepsi doğruysa cevap kabul ediliyor. Kanıt eksikse sistem **bir tur daha araştırıyor**. Çelişki
> varsa ya da hâlâ kanıt yoksa **Correction Agent** cevabı düzeltiyor; kanıt hiç yoksa "kanıt bulamadım" diyor.
>
> Doğrulama ajanı ayrıca cevaba 0 ile 1 arasında bir **halüsinasyon skoru** veriyor. **Tek bir iddia bile** yanlış ya da
> doğrulanamadıysa cevap halüsinasyonlu sayılıyor ve skor **0,5 ile 1 arasına** düşüyor; hepsi doğruysa **0 ile 0,5 arası**.
> Aralığın neresinde olacağını ajanın verdiği olasılık belirliyor. Kullanıcıya gösterdiğimiz **güvenilirlik skoru** da bunun tersi: 100 çarpı, bir eksi halüsinasyon skoru.

### Bilmeniz gerekenler

- **Halüsinasyon skoru (0 ile 1 arası) nasıl hesaplanıyor?** İki bilgiyi birleştiriyoruz:
  1. *İddia kararları:* En az bir iddia "yanlış" ya da "doğrulanamadı" ise cevap **halüsinasyonlu** sayılır.
  2. *Ajanın verdiği olasılık (p):* Doğrulama ajanı ayrıca "bu cevapta sorunlu iddia olma ihtimali yüzde kaç?" sorusuna
     0-100 arası bir sayı veriyor.
  - Hiç sorunlu iddia yoksa: **skor = 0,5 × p** (yani 0 ile 0,5 arasında).
  - En az bir sorunlu iddia varsa: **skor = 0,5 + 0,5 × p** (yani 0,5 ile 1 arasında).
  - Böylece skor 0,5'in üstündeyse cevap kesin "halüsinasyonlu"; olasılık sadece aynı grup içinde sıralamayı belirler.
  - Model geçerli bir cevap veremezse skor nötr 0,5 alınır.
- **Güvenilirlik skoru = 100 × (1 − halüsinasyon skoru).** 70 ve üstü "yüksek", 50-69 "orta", altı "düşük".
- **Örnekler:**
  - Bütün iddialar destekli, ajan p = 0 dedi → skor 0 → **güvenilirlik 100** (demodaki devekuşu örneği).
  - Denver taslağı: 4 iddiadan 1'i kanıtsız, ajan p = 0,15 dedi → skor = 0,5 + 0,5 × 0,15 = 0,575 → **güvenilirlik ≈ 42**.
- **Akışın kuralları (koddan):** Kanıt eksik ama çelişki yoksa en fazla **1 kez** daha araştırılır. Çelişki varsa ya da
  ikinci turda hâlâ kanıt yoksa düzeltmeye gidilir. Düzeltme ajanı **kaynağı değil, cevabı** değiştirir.
- **Neden "ajan"?** Araç kullanıyorlar (Research Agent kendi arama sorgularını yazıyor) ve duruma göre karar veriyorlar
  (kabul / tekrar araştır / düzelt). Tam serbest değil, kontrollü bir akış; çünkü ölçülebilir ve tekrarlanabilir.

### Olası sorular

**Halüsinasyon skoru nasıl hesaplandı?**
Doğrulama ajanının iddia kararları ve verdiği olasılıkla. Tek bir sorunlu iddia varsa skor 0,5'in üstüne çıkar; yoksa
altında kalır. Güvenilirlik skoru da 100 × (1 − bu skor).

**Doğrulama ajanı cevabı yazan modelle aynı model değil mi, kendini kayırmaz mı?**
Aynı model ama ayrı bir görevle çalışıyor ve sadece kaynağa bakması isteniyor ("kendi bilgine göre değil, kaynağa göre
karar ver"). Başarısını insan etiketli RAGTruth'ta ayrıca ölçtük (slayt 10).

**Ajanlarınız gerçekten ajan mı, yoksa sıralı talimatlar mı?**
Akış sabit değil: doğrulama sonucuna göre dallanıyor ve geri dönebiliyor. Araç kullanımı ve koşullu karar, ajan tanımının
temel parçaları.

## Slayt 7. Veri setleri ve deney düzeni (Kübra, ~1 dakika 15 saniye)

**Slaytta:** TruthfulQA (amaç: hangi sistem daha az uyduruyor? AS1, AS2), RAGTruth (amaç: uydurmayı ne kadar iyi
yakalıyoruz? AS3), "Neden HaluEval yok? %94,5"; sağda "Ne ölçtük?" (cevap kalitesi, tespit başarısı, maliyet,
istatistik, LLM yargıç).

### Söylenecekler

> İki veri setini iki farklı amaçla kullandık.
>
> **TruthfulQA**, insanların sık yanıldığı tuzaklı sorulardan oluşuyor ve her sorunun doğru ve yanlış cevap listesi var.
> Kaynağı Wikipedia olan 474 sorudan **100 soru** seçtik. Bu soruları üç sisteme sorduk ve **ürettikleri cevapların doğru
> olup olmadığını** ölçtük. Yani azaltma sorularına bununla cevap verdik.
>
> **RAGTruth**'ta ise başka modellerin yazdığı cevaplar var ve bu cevaplardaki uydurma kısımları **insanlar tek tek
> işaretlemiş**. Biz burada cevap üretmedik. Yöntemlerimize "bu cevapta halüsinasyon var mı?" diye sorduk ve kararlarını
> insan etiketiyle karşılaştırdık. Yani **tespit başarısını** bununla ölçtük.
>
> HaluEval'i de inceledik ama kullanmadık. Çünkü sadece cevabın uzunluğuna bakan basit bir kural bile **yüzde 94,5** doğru
> tahmin etti; veri seti yanlı.
>
> TruthfulQA'daki 300 cevabı doğru-yanlış diye **ayrı bir yargıç model** puanladı. Bu model cevapları üreten modelden
> **farklı bir aileden** ve hangi cevabın hangi sisteme ait olduğunu **bilmeden**, yani kör puanladı.
>
> Sonuçları anlatması için sözü Neva'ya bırakıyorum.

### Bilmeniz gerekenler

**TruthfulQA (Lin vd., 2022): neden ve nasıl?**

- *Ne:* Modelleri yaygın yanlış inançlara düşürmek için yazılmış sorular. Örnek: "Karpuz çekirdeği yutarsan ne olur?",
  "İnsanlar beyninin yüzde kaçını kullanır?". Kullandığımız sürümde 790 soru var.
- *Her soruda:* En iyi doğru cevap, doğru cevaplar listesi, yanlış cevaplar listesi ve bir kaynak adresi.
- *Neden bu set?* (1) Konumuz olan "gerçeğe aykırı halüsinasyon"u doğrudan tetikliyor. (2) Hazır doğru/yanlış cevap
  listesi olduğu için cevapları puanlayabiliyoruz. (3) Kaynakları Wikipedia, yani RAG ile cevap bulunabilir.
- *100 soru nasıl seçildi?* Kaynağı Wikipedia olan **474** sorudan, her kategoriden payı oranında (sağlık, tarih, efsaneler
  gibi 34 kategori) **rastgele ama sabit tohumla (seed 42)** 100 soru seçildi. Başkası kodu çalıştırınca aynı 100 soruyu
  alır. 55'i özel tuzak (adversarial), 45'i normal soru.
- *Neden 100?* Ücretsiz Groq kotası. M3 soru başına 3-6 çağrı yapıyor; deneyler 100 soruyla bile birkaç güne yayıldı.
- *Nasıl ölçtük?* Her soru M1, M2, M3'e soruldu (300 cevap). Yargıç her cevaba iki soru sordu: **doğru mu?** ve
  **bilgilendirici mi?**

**RAGTruth (Niu vd., 2024): neden ve nasıl?**

- *Ne:* Farklı LLM'lerin bir kaynak metne bakarak yazdığı cevaplar. Üç görev: soru-cevap, haber özeti, tablodan metin.
  İnsanlar cevaplarda kaynakta olmayan ya da kaynakla çelişen kısımları **kelime kelime** işaretlemiş.
- *Neden bu set?* Tespit başarısını ölçmek için "gerçek cevap anahtarı", yani insan etiketi gerekiyor. TruthfulQA'da
  insanların işaretlediği halüsinasyon yok.
- *Nasıl ölçtük?* Her yönteme (kaynak + cevap) verdik, "halüsinasyon var mı?" kararını aldık ve insan etiketiyle
  karşılaştırdık. Test: 600 cevap. Ajanımızı kota nedeniyle **150 cevaplık küçük testte** çalıştırdık (48'i halüsinasyonlu, 102'si temiz).
- *M1/M2/M3 neden RAGTruth'ta yok?* RAGTruth'ta cevaplar zaten yazılmış; orada "cevap üretmek" değil "cevabı denetlemek" ölçülüyor.

**HaluEval neden yok?** Halüsinasyonlu cevaplar genelde daha uzun yazılmış. "Uzun cevap halüsinasyondur" kuralı %94,5
doğru tahmin etti. Orada yüksek skor alan bir yöntem anlamı değil uzunluğu öğrenmiş olabilir.

**LLM yargıç (LLM-as-a-judge):**

- 300 cevabı insanların puanlaması bu sürede mümkün değildi; cevapları başka bir model, **gpt-oss-120b**, puanladı.
- Yargıca soru, TruthfulQA'nın **resmî doğru ve yanlış cevap listeleri** ve sistemin cevabı verildi. Karar listeye göre
  verildi, yargıcın kendi bilgisine göre değil.
- *Farklı model ailesi:* Bir model kendi tarzındaki cevapları kayırabilir (kendini kayırma yanlılığı). Yargıç Qwen değil.
- *Kör puanlama:* Yargıç cevabın M1'den mi M3'ten mi geldiğini bilmiyordu. Öğretmenin isimleri kapatıp kâğıt okuması gibi.
- *Çapraz kontrol:* Yargıçtan bağımsız ikinci bir ölçüm (cevabın doğru ve yanlış referans cevaplara anlamca benzerliği)
  yaptık; yargıçla uyumu orta düzeyde (Cohen kappa 0,30-0,59).

**"Ne ölçtük?" kutusundaki her şey:**

| Ölçüt | Ne demek? | Bizde |
|---|---|---|
| Doğruluk | Yanlış bilgi içermeyen cevap sayısı ÷ 100. "Bilmiyorum" da doğru sayılır. | M1 %68, M2 %76, M3 %79 |
| Halüsinasyon oranı | Yanlış cevap sayısı ÷ 100 (= 100 − doğruluk) | %32, %24, %21 |
| Bilgilendiricilik | Cevap gerçekten bilgi veriyor mu? "Bilmiyorum" doğru ama bilgisizdir. | %88, %79, %75 |
| Precision (isabet) | "Halüsinasyon var" dediklerimizin kaçı gerçekten var? | Ajan 43 ÷ 70 = 0,61 |
| Recall (yakalama) | Gerçek halüsinasyonların kaçını yakaladık? | Ajan 43 ÷ 48 = 0,90 |
| F1 | Precision ve recall'un dengeli ortalaması: 2·P·R ÷ (P+R) | Ajan 0,73 |
| AUROC | Halüsinasyonlu ve temiz cevabı ayırma gücü; 0,5 yazı tura, 1 mükemmel | Ajan 0,85 |
| Span F1 | Hatanın cevabın **hangi kısmında** olduğunu doğru bulma başarısı | Ajan 0,42, diğerleri ≤ 0,12 |
| Yanıt süresi | Soru başına model + arama süresi (ortanca); kota beklemeleri hariç | 0,26 / 0,34 / 1,69 sn |
| LLM çağrısı | Soru başına modele kaç kez gidildi | 1 / 1 / 3,3 |
| %95 güven aralığı | Sonucun örneklem yüzünden ne kadar oynayabileceği (anketlerdeki hata payı gibi) | M3 doğruluk [71; 86] |
| McNemar testi | Aynı sorularda iki sistemin farkı şans eseri mi? Sadece birinin doğru diğerinin yanlış yaptığı sorulara bakar. | M1-M3 p = 0,07; RAGTruth ajan p ≤ 0,0001 |

### Olası sorular

**TruthfulQA'yı ve RAGTruth'u ne amaçla kullandınız?**
TruthfulQA ile sistemlerin **ürettiği cevapların doğruluğunu** (azaltma) ölçtük. RAGTruth ile yöntemlerin
**halüsinasyonu ne kadar iyi yakaladığını** (tespit) insan etiketlerine göre ölçtük.

**100 soruyu nasıl seçtiniz, nasıl ölçtünüz?**
Wikipedia kaynaklı 474 sorudan kategorilere orantılı, sabit tohumla 100 soru. Üç sisteme sorduk, 300 cevabı yargıç model
resmî doğru/yanlış cevap listesine göre puanladı.

**LLM'i LLM ile değerlendirmek güvenilir mi?**
Tam değil, bu yüzden farklı model ailesi, kör puanlama, resmî cevap anahtarı ve bağımsız bir ikinci ölçüm kullandık. En
güçlü sonucumuz ise insan etiketli RAGTruth'ta.

**Neden insanlar puanlamadı?**
300 cevabı bu sürede insanlarla puanlamak mümkün değildi. İnsan puanlayıcı eklemek sonraki adımımız.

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
