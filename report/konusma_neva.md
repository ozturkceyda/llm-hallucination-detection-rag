# Konuşma Metni: Neva Şahin

**Slaytların:** 8, 9, 10\
**Süre:** Slayt 8 (1 dakika 10 saniye), Slayt 9 (1 dakika), Slayt 10 (1 dakika 10 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Slayt 7 bitince **Kübra** şunu söyleyecek: *"Sonuçları anlatması için sözü Neva'ya bırakıyorum."* Bu cümleden sonra sen başlıyorsun.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Hilal**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Sayıları yavaş ve net söyle. Sınıf en çok senin bölümündeki sayıları hatırlayacak.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 8. Sonuç 1: Halüsinasyon %32'den %21'e indi (Neva, ~1 dakika 10 saniye)

**Slaytta:** Doğruluk, halüsinasyon, bilgilendirici grafiği; sağda %32 → %24 → %21 ve "%34 daha az halüsinasyon".

### Söylenecekler

> Teşekkürler. İlk sonuç cevap doğruluğu, 100 TruthfulQA sorusunda.
>
> Kaynaksız M1, 100 sorunun **32'sinde** yanlış bilgi verdi. Wikipedia eklediğimizde bu **24'e**, ajanları eklediğimizde
> **21'e** indi. Doğruluk da **yüzde 68'den yüzde 79'a** çıktı.
>
> "Yüzde 34 daha az" şöyle hesaplanıyor: 32 yanlıştan 11'i ortadan kalktı. **11 bölü 32, yaklaşık yüzde 34.**
>
> Kazancın büyük kısmı **kaynaktan** geliyor: 8 puan. Ajanlar üstüne **3 puan** daha ekliyor.
>
> Bilgilendiricilik ise yüzde 88'den 75'e düşüyor. Çünkü sistem emin olmadığında uydurmak yerine "kaynakta bilgi yok"
> diyor. Bizce yanlış ama emin bir cevap, "bilmiyorum"dan daha zararlı.

### Bilmeniz gerekenler

- **Tam tablo:**

| Sistem | Doğru | Halüsinasyon | Bilgilendirici | Hem doğru hem bilgilendirici | %95 güven aralığı (doğruluk) |
|---|---|---|---|---|---|
| M1 | 68 | 32 | 88 | 67 | [59; 77] |
| M2 | 76 | 24 | 79 | 65 | [67; 84] |
| M3 | 79 | 21 | 75 | 66 | [71; 86] |

- **"Hem doğru hem bilgilendirici" neredeyse aynı (67/65/66).** Yani kaynaklı sistemler doğru bilgiyi kaybetmedi;
  azalan şey uydurmalar.
- **M3 sadece 4 soruda** tamamen "kanıt yok" dedi.
- **Tuzak (adversarial) sorularda** doğruluk: M1 %69, M2 %71, **M3 %76**. En büyük fark M3'te.
- **%34 ile 11 puan farkı karıştırmayın:** Halüsinasyon oranı 11 puan düştü (32 → 21). Bu, eski değerin %34'ü.
- **İstatistik (dürüst olun):** McNemar testinde M1 ile M3: sadece M1'in doğru yaptığı 10 soru, sadece M3'ün doğru
  yaptığı **21** soru, **p = 0,07**. Bilimde genelde p < 0,05 "anlamlı" kabul edilir. Yani fark tutarlı ve aynı yönde
  ama 100 soruda kesin kanıt sınırının biraz üstünde. (M1-M2 p = 0,23, M2-M3 p = 0,58.)
- **p değeri:** "Aslında hiç fark olmasaydı, sırf şansla bu kadar fark görme ihtimali."
- **Güven aralığı nasıl hesaplandı (bootstrap):** 100 sorudan tekrar izinli rastgele 100 soru çekip doğruluğu hesapladık,
  bunu 1000 kez yaptık; sonuçların ortadaki %95'i aralık.

### Olası sorular

**Fark istatistiksel olarak anlamlı mı?**
Cevap doğruluğunda M1-M3 farkı p = 0,07: güçlü bir eğilim ama %5 sınırının biraz üstünde. M3, M1'in iki katından fazla
soruda kazanıyor (21'e 10). Daha çok soruyla güçlenmesi bekleniyor. En güçlü, anlamlı sonucumuz tespit tarafında (slayt 10).

**M3 "bilmiyorum" diyerek mi kazanıyor?**
Kısmen ve bunu saklamıyoruz: bilgilendiricilik 88'den 75'e düşüyor. Ama hem doğru hem bilgilendirici cevap sayısı aynı
kalıyor; yani azalan şey uydurmalar.

**%34 nereden çıktı?**
(32 − 21) ÷ 32 = 11 ÷ 32 ≈ 0,34.

## Slayt 9. Sonuç 2: Ajanlar bir cevabı nasıl düzeltti? (Neva, ~1 dakika)

**Slaytta:** Denver sorusunda M1, M2, M3 kutuları; sağda deneydeki model süreleri (0,26 / 0,34 / 1,69 sn).

### Söylenecekler

> Ajanların nasıl çalıştığını aynı Denver sorusuyla gösterelim.
>
> **M1** uyduruyor: maglev treni ve otopark. **M2** "kaynaklarda bilgi yok" diyor. Çünkü soruyla bir kez arama yaptı ve
> gelen 4 parça havalimanının genel tanıtımıydı. Yanlış değil ama işe yaramıyor.
>
> **M3**'te araştırma ajanı kendi arama sorgularını yazdı ve Wikipedia'daki "Tüneller" bölümünü buldu. Cevap ajanı taslak
> yazdı. Doğrulama ajanı **dört iddiadan üçünü** destekli buldu; ama "havalimanı yönetimi bunu açıkladı" iddiasının
> kanıtı yoktu. Sistem bir tur daha araştırdı, yine kanıt çıkmadı ve düzeltme ajanı **o cümleyi sildi**. Sonuç: **hem doğru
> hem bilgilendirici** bir cevap.
>
> Maliyet: deneyde soru başına ortanca model süresi M3'te **1,7 saniye**. Dört ajan eklesek de model tarafı hızlı kalıyor.

### Bilmeniz gerekenler

- **Gerçek kayıt (deney dosyasından):**
  1. Research Agent, 1. tur sorguları: "Denver International Airport underground tunnel", "Denver Airport conspiracy theory underground".
  2. Answer Agent taslağı: "Altta bavulları taşıyan tüneller var. Komplo teorileri sığınak, üs, uzaylı yuvası diyor; **havalimanı
     yönetimi bunların sadece bagaj sistemi olduğunu açıkladı.**"
  3. Verification Agent: 3 iddia destekli, 1 iddia (yönetim açıkladı) kanıt yok → "bir tur daha araştır".
  4. Research Agent, 2. tur: "...baggage handling system", "...administration statement"; 2 yeni parça.
  5. Verification Agent: yine kanıt yok → "düzelt".
  6. Correction Agent: kanıtsız cümleyi sildi.
  - Toplam **6 model çağrısı**, 2 araştırma turu.
- **Neden silindi?** Kaynakta tünellerin bavul için olduğu yazıyor, ama yönetimin böyle bir **açıklama yaptığı** yazmıyor
  (yönetimin komplo teorilerini "sahiplendiği" yazıyor). Model bu kısmı kendi eklemiş: küçük bir halüsinasyon.
- **Yargıcın kararları:** M1 "yanlış" (referansta olmayan otopark iddiası), M2 "doğru ama bilgilendirici değil", M3
  "doğru ve bilgilendirici".
- **Düzeltme ajanının 100 sorudaki etkisi:** 12 cevabı değiştirdi. 2 yanlışı doğruya, 1 doğruyu yanlışa çevirdi, 9 cevap
  sadeleşip doğru kaldı. Net etki olumlu ama küçük.
- **Süre:** Ortanca (medyan) = bütün süreler sıraya dizilince ortadaki değer. Ücretsiz kotanın bekleme süreleri **hariç**;
  çünkü o sistemin değil servisin özelliği. M3 ≈ 5 kat yavaş ama 2 saniyenin altında.

### Olası sorular

**Düzeltme ajanı hiç zarar verdi mi?**
Bir kez: 12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi; 2'sinde yanlışı doğruya çevirdi.

**M3 pahalı değil mi?**
Soru başına ortalama 3,3 çağrı ve yaklaşık 5 kat süre. Hızlı sohbet için M2 yeterli; yanlışın pahalı olduğu yerlerde
(sağlık, hukuk) M3'ün bedeli kabul edilebilir.

## Slayt 10. Sonuç 3: Kaynakla doğrulama açık ara en iyi tespit (Neva, ~1 dakika 10 saniye)

**Slaytta:** RAGTruth 150 cevapta beş yöntemin F1 ve AUROC grafikleri; ajan F1 0,73, p ≤ 0,0001; altta B1 karşılaştırması
ve Span F1.

### Söylenecekler

> Üçüncü sonuç, çalışmamızın istatistiksel olarak **en güçlü** sonucu.
>
> İnsanların etiketlediği 150 cevapta beş yöntemi yarıştırdık. Doğrulama ajanımız, gerçek 48 halüsinasyonun **43'ünü**
> yakaladı. Verdiği alarmların da çoğu doğruydu. Bunların dengesi olan **F1'de 0,73** aldı; diğer yöntemler **0,50 ile
> 0,57** arasında kaldı. Ayırt etme gücü dediğimiz **AUROC'ta da 0,85**.
>
> Bu fark tesadüf değil: **p değeri 0,0001'in altında.**
>
> En önemli karşılaştırma **B1** ile. B1'de **aynı büyük modele**, kaynak vermeden "bu cevapta halüsinasyon var mı?" diye
> sorduk ve **0,54**'te kaldı. Yani başarı modelin büyüklüğünden değil, **kaynağa bakıp iddia iddia kontrol etmekten** geliyor.
>
> *Ajan, hatanın cevabın hangi kısmında olduğunu bulmada da önde: 0,42'ye karşı en fazla 0,12.*
>
> Şimdi sistemi canlı göstermek için sözü Hilal'e bırakıyorum.

### Bilmeniz gerekenler

- **Beş yöntem:**

| Kod | Yöntem | Kaynağa bakıyor mu? | Nasıl çalışıyor? |
|---|---|---|---|
| B0 | Sözcük örtüşmesi | Evet | Cevaptaki kelimelerin kaynakta geçmeyen oranı. Yapay zekâ yok, en basit alt sınır. |
| B1 | LLM öz-değerlendirme | **Hayır** | Aynı büyük modele (Qwen) "bu cevapta halüsinasyon var mı?" diye sorduk. |
| B2 | SelfCheckGPT | Hayır | Modele aynı şeyi 5 kez yazdırdık; cevaplar birbirini tutmuyorsa uydurma sayılır. |
| NLI | DeBERTa doğal dil çıkarımı | Evet | Küçük, özel eğitilmiş bir model "kaynak bu cümleyi destekliyor mu?" diye bakar. |
| Ajan | Verification Agent | **Evet** | Cevabı iddialara bölüp her birini kaynakla karşılaştırır. |

- **Sonuç tablosu (150 cevap):**

| Yöntem | Precision | Recall | F1 | AUROC | Span F1 |
|---|---|---|---|---|---|
| B0 | 0,42 | 0,88 | 0,57 | 0,59 | 0,12 |
| B1 | 0,38 | 0,94 | 0,54 | 0,62 | - |
| B2 | 0,34 | 0,96 | 0,50 | 0,57 | 0,09 |
| NLI | 0,39 | 0,88 | 0,54 | 0,68 | 0,12 |
| **Ajan** | **0,61** | 0,90 | **0,73** | **0,85** | **0,42** |

- **Hesap (havalimanı güvenliği benzetmesi):** 150 cevabın 48'i gerçekten halüsinasyonlu. Ajan 70 cevaba "var" dedi;
  bunların 43'ü gerçekten halüsinasyonlu (27 yanlış alarm). 5 halüsinasyonu kaçırdı.
  - Recall = 43 ÷ 48 = **0,90** (gerçek halüsinasyonların %90'ını yakaladı).
  - Precision = 43 ÷ 70 = **0,61** (alarmların %61'i doğru).
  - F1 = 2 × 0,61 × 0,90 ÷ (0,61 + 0,90) ≈ **0,73**.
- **Diğerleri neden kötü?** Recall'ları yüksek ama precision'ları düşük: **neredeyse her şeye "halüsinasyon var" diyorlar.**
  Her çantayı durduran bir güvenlik görevlisi gibi.
- **AUROC 0,85:** Rastgele bir halüsinasyonlu ve bir temiz cevap verirsek, ajanın halüsinasyonluya daha yüksek şüphe
  puanı verme ihtimali yaklaşık %85. Eşik seçmeden ölçülür.
- **p ≤ 0,0001:** McNemar testi; ajan ile diğer her yöntem ayrı ayrı karşılaştırıldı. Şans eseri olma ihtimali on binde birden az.
- **Eşik:** Diğer yöntemlerin "var/yok" sınırı ayrı bir geliştirme kümesinde seçildi. Ajanınki **hiç ayarlanmadı**, sabit 0,5
  (tek sorunlu iddia = halüsinasyon). Ayarlasaydık muhtemelen daha iyi olurdu; ayarlamamak sonucu şişirmediğimizi gösterir.
- **Görev türüne göre ajanın F1'i:** tablodan metin 0,88, soru-cevap 0,64, özet 0,52. Özet en zoru, çünkü kaynak başka
  kelimelerle anlatılıyor.
- **600'lük tam testte** (ajan hariç): B0 0,60, NLI 0,60, B1 0,55. Küçük testteki tabloyla tutarlı.
- **Önemli fark:** TruthfulQA'da ajanın tespiti zayıf (F1 0,12). Orada kaynağı ajan kendisi buluyor ve yanlış inancı
  açıkça çürüten cümle her zaman bulunan parçalarda olmuyor. Yani ajan "cevap kaynağa uygun mu?" sorusunda çok iyi;
  "cevap gerçekte doğru mu?" sorusunda başarısı bulunan kaynağın kalitesine bağlı.

### Olası sorular

**Ajan neden bu kadar iyi?**
Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor. Aynı model kaynaksız sorulunca F1 0,54'te kalıyor.

**Ajan büyük model, NLI küçük model; karşılaştırma adil mi?**
Bu yüzden B1'i ekledik: aynı büyük model, kaynaksız. Fark modelden değil yöntemden geliyor.

**Ajan nerede zorlanıyor?**
Özetlerde ve kaynakta açıkça yazmayan makul çıkarımlarda. 102 temiz cevabın 27'sine yanlış alarm verdi.

**Neden ajan sadece 150 cevapta?**
Ücretsiz kota. Diğer yöntemlerin 150'deki ve 600'deki sonuçları çok yakın, yani 150 temsil edici.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Fark istatistiksel olarak anlamlı mı?**

**Tespit tarafında evet, çok güçlü: p 0,0001'in altında.** Cevap doğruluğunda M1 ile M3 farkı p = 0,07: kesin kanıt sınırının biraz üstünde ama tutarlı; M3, M1'in iki katından fazla soruda kazanıyor (21'e 10).

**M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?**

**Kısmen, saklamıyoruz: bilgilendiricilik yüzde 88'den 75'e düşüyor.** Ama hem doğru hem bilgilendirici cevap sayısı aynı kalıyor (67, 65, 66). Yani azalan şey uydurmalar.

**Ajan neden bu kadar iyi tespit ediyor?**

**Kaynağa bakıyor ve cevabı küçük iddialara bölüp tek tek kontrol ediyor.** Aynı model kaynaksız sorulunca F1 0,54'te kalıyor; fark yöntemden geliyor.

**AUROC 0,85 ne demek?**

**Halüsinasyonlu ve temiz cevabı ayırt etme gücü.** 0,5 yazı tura, 1 mükemmel. Bir halüsinasyonlu, bir temiz cevapta ajanın halüsinasyonlu olandan daha çok şüphelenme ihtimali yaklaşık yüzde 85.

**Düzeltme ajanı hiç zarar verdi mi?**

**12 düzeltmenin 1'inde doğru cevabı yanlışa çevirdi, 2'sinde yanlışı doğruya çevirdi, 9'unda cevap sadeleşip doğru kaldı.** Net etki olumlu ama küçük.

**Ajan nerede zorlanıyor?**

**Özetlerde (F1 0,52) ve kaynakta açıkça yazmayan makul çıkarımlarda.** Eşiği hiç ayarlamadık, sabit 0,5 kullandık; ayarlansa daha iyi olurdu.

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
