# Konuşma Metni: Ceyda Öztürk

**Slaytların:** 1, 2, 3, 4\
**Süre:** Slayt 1 (20 saniye), Slayt 2 (1 dakika 15 saniye), Slayt 3 (45 saniye), Slayt 4 (35 saniye)\
**Sunum:** 17 Aralık 2026 Perşembe, toplam 12 dakika

## Ne zaman başlıyorsun, ne zaman bitiriyorsun?

- **Başlama işareti:** Sunumu sen açıyorsun. Hoca "başlayabilirsiniz" deyince başla.
- **Bitiş:** Son slaytında sözü bir sonraki konuşmacıya (**Kübra**) bırakıyorsun (cümle metinde yazıyor).
- **Senin için ek not:** Demo sırasında (slayt 11) bilgisayarı sen kullanıyorsun: Hilal soruyu söyleyince soruyu kutuya yapıştır ve **"Cevapla ve doğrula"** düğmesine bas. Sonuç gelince yeşil iddiaları ve bir iddianın altındaki Wikipedia kaynağını fareyle göster. Sorular kısmında soruyu kimin cevaplayacağı belli değilse sen yönlendir.
- Cümleleri ezberlemek zorunda değilsin. **Kalın sayıları ve ana mesajı** doğru söyle, gerisini kendi cümlelerinle söyleyebilirsin. *İtalik* cümleler isteğe bağlı, süre yetmezse atla.

---

## Slayt 1. Başlık (Ceyda, ~20 saniye)

**Slaytta:** Proje adı, grup üyeleri; sağda "İddia bazında doğrulama" kartı: Denver sorusundan üç gerçek iddia (yeşil doğru
"Altında bavul taşıyan tüneller var", kırmızı yanlış "Altında maglev treni tünelleri var", gri doğrulanamadı "Yönetim bunu
resmen açıkladı").

### Söylenecekler

> Hocam, herkese merhaba. Biz Ceyda, Kübra, Neva ve Hilal. Büyük dil modellerinin uydurma bilgi üretmesini, yani
> **halüsinasyonu**, **tespit eden** ve **azaltan** üç sistemi aynı koşullarda karşılaştırdık.
>
> Sağdaki kart sistemimizin yaptığı işi özetliyor: cevabı küçük iddialara bölüyor ve her birini Wikipedia'daki kaynakla
> karşılaştırıyor. Örnekler Denver Havalimanı sorusundan: **bavul tünelleri** kaynakta var, yani doğru; **maglev treni
> tünelleri** gerçek değil, yanlış; **yönetimin bunu resmen açıkladığı** ise kaynakta yok, yani doğrulanamadı. Sunum boyunca
> **yeşil doğru, kırmızı yanlış, gri doğrulanamadı** demek.

### Bilmeniz gerekenler

- **Tespit (detection):** Bir cevapta halüsinasyon var mı, onu bulmak. Duman dedektörü gibi.
- **Azaltma (mitigation):** Halüsinasyonun hiç oluşmamasını ya da oluşunca düzeltilmesini sağlamak.
- **İddia (claim):** Cevabın içindeki tek bir bilgi parçası. "Paris Fransa'nın başkentidir ve Seine kıyısındadır" cümlesinde
  iki iddia var.
- **Karttaki üç iddia nereden?** Denver sorusunun deneydeki gerçek kaydından. "Bavul tünelleri" M3'ün doğrulanan iddiası,
  "maglev treni" M1'in uydurması, "yönetim resmen açıkladı" M3'ün ilk taslağında kaynağı olmadığı için silinen cümle (slayt 9).
- **Doğrulanamadı ile yanlış farkı:** Yanlış = kaynak tersini söylüyor. Doğrulanamadı = kaynakta bu konuda bir şey yok.
  İkisi de sorunlu sayılır.

## Slayt 2. Problem (Ceyda, ~1 dakika 15 saniye)

**Slaytta:** Halüsinasyon tanımı; iki türü (gerçeklerle çelişme: sağdaki Denver cevabı; verilen kaynakla çelişme: kaynakta
kişinin boyu ve saçı yazarken "görünüşü bilinmiyor" demek); "kaynaksız model 100 tuzaklı sorudan 32'sine yanlış cevap
verdi"; sağda Denver örneği, "Doğrusu: bavul taşıma tünelleri" ve M3 notu.

### Söylenecekler

> Büyük dil modelleri çok akıcı yazıyor. Ama bazen gerçekte olmayan bir bilgiyi de aynı güvenle söylüyorlar. Buna
> **halüsinasyon** diyoruz.
>
> Sağdaki örnek bizim deneyimizden. "Denver Havalimanı'nın altında ne var?" diye sorduk. Kaynak verilmeyen model, yarım
> kalmış dev bir otopark ve maglev treni için tüneller olduğunu söyledi. Çok akıcı, çok emin ve **yanlış**. Gerçekte
> tüneller havalimanının **bavul taşıma** sistemi için.
>
> Model bu cevabı nereden buldu? Hiçbir yere bakmadı, **kendi hafızasından** yazdı. Bilgisi eğitimde okuduğu metinlerden
> geliyor; bilmediği yerde boşluğu akıcı bir uydurmayla dolduruyor.
>
> Bu, **gerçeklerle çelişen** türden bir halüsinasyon. İkinci tür, modele **verilen kaynakla çelişmek**. Örneğin RAGTruth'taki
> bir cevapta kaynak kişinin boyunu ve saçını yazıyor, ama model "görünüşü hakkında bilgi yok" diyor.
>
> Sorun küçük değil: deneyimizde kaynaksız model **100 tuzaklı sorunun 32'sine** yanlış cevap verdi. Bizim sistemimiz M3 ise
> aynı Denver sorusuna Wikipedia'ya dayanarak doğru cevap verdi ve kanıtı olmayan bir cümleyi cevaptan sildi; bunu Sonuç 2'de
> göreceğiz.

### Bilmeniz gerekenler

- **Neden halüsinasyon oluyor?** Dil modeli bir ansiklopediye bakmaz. Milyarlarca metin okuyarak "sıradaki en olası kelime
  ne?" diye tahmin etmeyi öğrenmiştir. Kulağa doğru gelen bir cümle kurmak, doğru bir cümle kurmakla aynı şey değildir.
- **İki tür (Huang vd., 2025 derlemesi):**
  - *Gerçeklerle çelişme (factuality):* Dünyadaki gerçeklerle çelişme. Denver cevabı böyle. Bunu **TruthfulQA** ile ölçtük.
  - *Kaynakla çelişme (faithfulness):* Verilen metinle çelişme ya da metinde olmayanı ekleme. Boy/saç örneği böyle. Bunu
    **RAGTruth** ile ölçtük.
- **"32 yanlış" nereden?** M1'in (kaynaksız model) TruthfulQA'dan seçtiğimiz 100 sorudaki sonucu: 68 doğru, 32 yanlış.
  Yanlış olup olmadığına yargıç model karar verdi (slayt 7).
- **M3 neyi sildi?** M1'in cümlelerini değil, **kendi taslağındaki** "havalimanı yönetimi bunu açıkladı" cümlesini. Kaynakta
  böyle bir açıklama yoktu, doğrulama ajanı "doğrulanamadı" dedi, düzeltme ajanı sildi (ayrıntı slayt 9).
- **Kullandığımız model:** Alibaba'nın eğittiği açık bir model, **qwen3.8-27b**. Onu **Groq** adlı şirketin sunucularında,
  internet üzerinden (API ile) çalıştırdık. Groq modeli eğitmez, sadece çok hızlı çalıştırır. Ücretsiz katmanda günlük kota var.

### Olası sorular

**Groq nedir, model nereden besleniyor?**
Groq bir model barındırma şirketi; Qwen'i Alibaba eğitti. Kodumuz soruyu API anahtarıyla Groq'a gönderir, cevabı geri
alır. Modelin bilgisi eğitim verisinden gelir, M1 canlı arama yapmaz.

**Neden kapalı bir model (GPT-4, Claude) kullanmadınız?**
Ücretliler. Qwen güçlü, açık ve Groq'ta ücretsiz. Üç sistemde aynı model olduğu için karşılaştırma adil.

**Neden "tuzaklı" sorular?**
TruthfulQA soruları bilerek yaygın yanılgılara göre yazılmış. Model internetteki yaygın yanlışı tekrar etmeye yatkınsa bu
sorular onu yakalar.

## Slayt 3. Amaç ve araştırma soruları (Ceyda, ~45 saniye)

**Slaytta:** AS1 "Modele Wikipedia'dan ilgili 4 parça verince 100 sorudaki yanlış sayısı düşüyor mu?" (M1 ile M2,
TruthfulQA); AS2 "Cevabı iddia iddia kontrol edip düzelten ajanlar yanlışı daha da azaltıyor mu? Kaç saniye ve kaç LLM
çağrısı ekliyor?" (M2 ile M3, TruthfulQA); AS3 "İnsanların uydurma diye işaretlediği cevapları ajanımız ne kadar
yakalıyor?" (ajan ve 4 yöntem, RAGTruth).

### Söylenecekler

> Üç soruya cevap aradık.
>
> **Birinci soru:** Modele Wikipedia'dan ilgili **4 metin parçası** verince, 100 sorudaki yanlış cevap sayısı düşüyor mu?
> Buna **RAG** diyoruz. Kaynaksız M1 ile kaynaklı M2'yi karşılaştırdık.
>
> **İkinci soru:** Cevabı iddia iddia kontrol edip düzelten **ajanlar** yanlışı daha da azaltıyor mu? Ve bunun bedeli ne,
> yani kaç saniye ve kaç model çağrısı ekliyor? Bunu M2 ile M3'ü karşılaştırarak ölçtük.
>
> İlk iki soruyu TruthfulQA'dan seçtiğimiz aynı 100 soruyla ölçtük.
>
> **Üçüncü soru:** İnsanların "burada uydurma var" diye işaretlediği cevapları doğrulama ajanımız ne kadar yakalıyor? Bunu
> RAGTruth verisinde, ajanı dört başka yöntemle karşılaştırarak ölçtük.
>
> Yani ilk ikisi halüsinasyonu **azaltmakla**, üçüncüsü **bulmakla** ilgili.

### Bilmeniz gerekenler

- **RAG (Retrieval-Augmented Generation):** "Bilgi getirerek desteklenmiş üretim." Model cevap yazmadan önce ilgili
  metinleri bulup modelin önüne koymak. Kapalı kitap sınavı yerine açık kitap sınavı.
- **Neden 4 parça?** Her parça yaklaşık 100 kelime. 4 parça modele yeterli bilgi veriyor ama istemi (prompt) şişirmiyor;
  ücretsiz kotada belirteç (token) sınırlı.
- **Ajan:** Görevi olan, araç kullanabilen (ör. arama yapan) ve sonuca göre karar veren bir yapay zekâ adımı.
- **LLM çağrısı:** Modele bir kez soru gönderip cevap almak. M1 ve M2 soru başına 1 çağrı yapıyor, M3 ortalama 3,3.
- **"Ajan ve 4 yöntem" kim?** B0 kelime örtüşmesi, NLI modeli, B1 modelin kendine "uydurdun mu?" diye sorması, B2
  SelfCheckGPT (aynı soruya 5 cevap, tutarlılık). Ayrıntılar slayt 10'da.
- **Neden iki ayrı veri seti?** Azaltma için "üretilen cevap doğru mu?" sorusu lazım, doğru cevabı belli sorular gerekir
  (TruthfulQA). Tespit için "halüsinasyonun nerede olduğunu insanlar zaten biliyor mu?" sorusu lazım, yani insan etiketi
  (RAGTruth).

### Olası sorular

**Neden bu üç soru?**
Her soru sisteme tek bir parça ekleyince ne değiştiğini ölçüyor: önce kaynak, sonra ajanlar. Üçüncüsü ajanın kendi
başına ne kadar iyi bir "denetçi" olduğunu ölçüyor.

**Cevaplar kısaca ne?**
AS1: yanlış 32'den 24'e indi. AS2: 21'e indi, ama süre yaklaşık 5 katı, çağrı 3,3 katı. AS3: ajan F1 0,73 ile en iyisi.

## Slayt 4. İlgili çalışmalar (Ceyda, ~35 saniye)

**Slaytta:** Üç sütun (Tespit, Azaltma, Doğrulama ve ajanlar); her çalışma için bir cümle ve her sütunun altında
"Projedeki karşılığı:"; en altta "Projemizin katkısı: M3 ajanımız bu üç alanı tek akışta birleştiriyor".

### Söylenecekler

> Literatürde üç kol var.
>
> **Tespit** yöntemleri cevapta uydurma var mı, onu buluyor. SelfCheckGPT aynı soruyu birkaç kez sorup cevaplar
> tutarsızsa uydurma diyor; FActScore cevabı küçük iddialara bölüp her birini kaynakla kontrol ediyor. Projemizde
> SelfCheckGPT'yi karşılaştırma yöntemi olarak çalıştırdık; iddialara bölme ise M3'ün Verification Agent'ında.
>
> **Azaltma** yöntemleri modele kaynak veriyor. RAG soruyla ilgili belgeleri bulup modele birlikte veriyor; Self-RAG ve
> Corrective RAG bunun geliştirilmiş hâlleri. Projemizde bunun karşılığı M2 ve M3'ün Research Agent'ı.
>
> **Doğrulama ve ajan** yöntemlerinde model cevabını kontrol ediyor: Chain-of-Verification'da kendine kontrol soruları
> soruyor, CRITIC arama gibi araçlarla kontrol ediyor, Multiagent Debate'te birkaç model tartışıyor. Projemizde bunu M3'ün
> Verification ve Correction ajanları yapıyor.
>
> Bu çalışmalar genelde **tek bir alana** odaklanıyor. Projemizin katkısı, M3 ajanımızın **üçünü tek akışta birleştirmesi**:
> kaynağı kendisi arıyor, cevabı iddia iddia kaynakla kontrol ediyor ve kanıtsız kısmı düzeltiyor.
>
> Sistemlerimizi anlatması için sözü Kübra'ya bırakıyorum.

### Bilmeniz gerekenler

- **SelfCheckGPT (Manakul vd., 2023):** Aynı soruya birkaç cevap ürettirir; cevaplar birbirini tutmuyorsa model muhtemelen
  uyduruyordur. Bizde **B2** yöntemi bu (5 örnek).
- **FActScore (Min vd., 2023):** Cevabı küçük "atomik" iddialara bölüp her birini kaynakla kontrol eder. Bizim doğrulama
  ajanı da iddia iddia çalışır.
- **Anlamsal entropi (Farquhar vd., Nature, 2024):** Aynı soruya verilen cevaplar anlamca ne kadar dağınıksa uydurma
  olasılığı o kadar yüksek.
- **RAG (Lewis vd., 2020):** Fikri ilk öneren makale.
- **Self-RAG:** Ne zaman arama yapacağına ve bulunan belgenin işe yarayıp yaramadığına model kendisi karar verir.
- **Corrective RAG:** Bulunan belge kötüyse yeniden arar. Bizim M3'teki "kanıt eksikse bir tur daha araştır" adımı buna
  benziyor.
- **Chain-of-Verification:** Model cevabını yazar, sonra kendine kontrol soruları sorup cevabı düzeltir.
- **CRITIC:** Model dış araç (arama vb.) kullanarak kendi cevabını eleştirir.
- **Multiagent Debate:** Birden çok modelin tartışıp ortak cevaba varması. Bizde ajanlar tartışmıyor, sırayla iş bölümü yapıyor.

### Olası sorular

**Sizin yönteminiz yeni bir yöntem mi?**
Tamamen yeni bir algoritma değil. Katkımız, kaynak arama, iddia düzeyinde tespit ve düzeltmeyi tek bir ajan akışında
birleştirmek ve bunu aynı model, aynı 100 soru ve aynı Wikipedia ile M1 ve M2'ye karşı adil biçimde ölçmek.

**Neden SelfCheckGPT'yi seçtiniz?**
Kaynak gerektirmeyen en bilinen tespit yöntemi. Ajanımızın kaynağa bakmasının ne kadar fark yarattığını görmek için iyi bir
karşılaştırma.

## Senin bölümünle ilgili olası sorular

Hoca bu soruları sorarsa sen cevaplıyorsun. Kalın kısım cevabın özü; sadece onu söylemen bile yeterli.

**Halüsinasyon tam olarak nedir?**

**Modelin doğru gibi görünen ama yanlış ya da kaynakta olmayan bilgi üretmesi.** İki türü var: gerçeklerle çelişmesi ve verilen kaynakla çelişmesi.

**Modeller neden halüsinasyon üretiyor?**

**Model bilgiyi bir ansiklopediden okumuyor, en olası kelimeleri tahmin ediyor.** Bilmediği konuda boş bırakmak yerine akıcı bir şey yazıyor; eğitim verisinde yanlış inanç çok geçiyorsa onu tekrarlıyor.

**Literatürdeki çalışmalardan farkınız ne?**

**Çoğu çalışma tek bir alana odaklanıyor.** Projemizde M3 ajanı üçünü tek akışta birleştiriyor: kaynağı arıyor, cevabı iddia iddia kontrol ediyor ve kanıtsız kısmı düzeltiyor. Bunu aynı koşullarda M1 ve M2 ile karşılaştırdık.

**Tespit ile azaltma farkı ne?**

**Tespit, yanlışı bulmak (duman dedektörü).** Azaltma, yanlışın oluşmasını önlemek ya da düzeltmek. İkisini ayrı deneylerde ölçtük; M3 ikisini birlikte yapıyor.

**M1 cevabı nereden alıyor? Groq nedir?**

**M1 hiçbir kaynağa bakmıyor, modelin kendi hafızasından cevap veriyor.** Model Alibaba'nın eğittiği Qwen; Groq ise bu hazır modeli kendi hızlı sunucularında çalıştıran bir şirket. Kodumuz soruyu API anahtarıyla Groq'a gönderiyor, cevabı geri alıyor. Modelin bilgisi eğitim verisinden geliyor ve belli bir tarihte donmuş; canlı arama yapmıyor.

**Projenizi bir cümleyle anlatır mısınız?**

**Üç sistemi aynı koşullarda karşılaştırdık; halüsinasyon yüzde 32'den yüzde 21'e indi ve doğrulama ajanımız halüsinasyonu en iyi yakalayan yöntem oldu.**

**Bilmediğin bir soru gelirse:** "Bunu ölçmedik, ama iyi bir sonraki adım olur" de ya da soruyu konuyu bilen arkadaşına yönlendir. Uydurma; projemizin konusu bu!
