# Çalışma Rehberi: Projeyi 20 Dakikada Anlamak

Bu rehber grup üyeleri için yazıldı. Amaç: sunumda ve hocanın sorularında herkesin projeyi kendi cümleleriyle
anlatabilmesi. Teknik terimlerin İngilizcesi parantez içinde verildi, çünkü hoca ve makaleler bu terimleri kullanır.
Sayılar (sonuçlar) deneyler bitince `report/sonuc_tablolari.md` dosyasında olacak.

---

## 1. Proje bir cümlede

Büyük dil modelleri (Large Language Models, LLM) bazen akıcı ama **yanlış** ya da **kaynakta olmayan** bilgi üretir.
Buna **halüsinasyon (hallucination)** denir. Biz (1) bu yanlışları **tespit eden (detection)** ve (2) Wikipedia'dan kanıt
bularak **azaltan (mitigation)** üç sistemi aynı koşullarda karşılaştırdık.

## 2. İki tür halüsinasyon

| Tür | Ne demek? | Örnek | Bizim veri setimiz |
|---|---|---|---|
| Gerçeğe aykırılık (factuality) | Cevap dünyadaki gerçeklerle çelişir | "Karpuz çekirdeği yutarsan midende karpuz biter" | TruthfulQA |
| Kaynağa sadakatsizlik (faithfulness) | Cevap, modele verilen belgede olmayan ya da onunla çelişen bilgi içerir | Belgede "2019" yazarken özette "2021" | RAGTruth |

## 3. İki deney

**Deney 2 (ana deney): Hangi sistem daha doğru cevap veriyor?** TruthfulQA'dan 100 soru, üç sistem.

**Deney 1: Halüsinasyonu ne kadar iyi yakalıyoruz?** RAGTruth'ta insanların işaretlediği cevaplar üzerinde,
tespit yöntemlerinin karşılaştırılması.

(Numaralar tarihsel: önce tespit deneyi kuruldu, sonra ana deney eklendi.)

## 4. Üç sistem (M1, M2, M3)

| Sistem | Nasıl çalışır? | Benzetme |
|---|---|---|
| **M1 Standart LLM** | Soru doğrudan modele gider, model ezberinden cevap verir | Kitapsız sınava giren öğrenci |
| **M2 LLM + RAG** | Önce Wikipedia'dan soruya en benzer 4 parça bulunur, model bu parçalara bakarak cevap verir | Açık kitap sınavı |
| **M3 LLM + RAG + Multi-Agent** | Dört "ajan" sırayla çalışır: araştır, cevapla, kontrol et, gerekirse düzelt | Açık kitap + cevabını bir arkadaşına kontrol ettiren öğrenci |

**Adil karşılaştırma için:** üç sistemde aynı model (`qwen/qwen3.8-27b`), aynı sıcaklık (temperature = 0, yani her seferinde
aynı cevap), aynı "1-2 cümle cevap ver" talimatı ve aynı Wikipedia havuzu kullanıldı. M2'nin istemi (prompt) ile M3'ün
cevap yazan ajanının istemi **birebir aynı**. Yani M3 ile M2 arasındaki fark **yalnızca eklenen ajanlardan** gelir.

### RAG (Retrieval-Augmented Generation) nedir?
"Geri getirme ile desteklenmiş üretim". Modelin ezberine güvenmek yerine, cevap yazmadan önce bir bilgi kaynağından
ilgili metinleri bulup modele vermek. Bizde adımlar:
1. **Derlem (corpus):** 100 sorunun TruthfulQA'daki Wikipedia kaynak sayfaları + her soru için Wikipedia aramasının ilk 3 sonucu. Hepsi tek havuzda.
2. **Parçalama (chunking):** Sayfalar ~100 sözcüklük parçalara bölünür.
3. **Gömme (embedding):** Her parça bir sayı vektörüne çevrilir (`BAAI/bge-small-en-v1.5` modeli). Anlamca benzer metinlerin vektörleri birbirine yakın olur.
4. **FAISS:** Vektörlerde hızlı benzerlik araması yapan kütüphane (Facebook AI Similarity Search). Soruya en yakın k = 4 parça seçilir.

### M3'ün dört ajanı (LangGraph ile)
**Ajan (agent):** belirli bir görevi olan, kendi kararını veren LLM adımı. **LangGraph:** bu adımları bir akış şeması
(graph) olarak bağlayan kütüphane; hangi adımdan sonra hangisinin çalışacağına duruma göre karar verir.

1. **Research Agent (araştırma):** Soru için 2 arama sorgusu yazar, Wikipedia havuzundan kanıt getirir.
2. **Answer Generation Agent (cevap):** Kanıta bakarak taslak cevap yazar (M2 ile aynı istem).
3. **Verification Agent (doğrulama):** Taslağı küçük iddialara (claims) böler, her birine üç etiketten birini verir:
   **supported** (kaynak destekliyor), **contradicted** (kaynak çelişiyor), **not_enough_info** (kaynakta yok).
4. Karar:
   - Hepsi destekli: taslak kabul edilir.
   - Çelişki yok ama kanıt eksik: Research Agent **bir tur daha** araştırır (en fazla 2 tur).
   - Çelişki var ya da 2. turda hâlâ eksik: **Correction Agent (düzeltme)** cevabı kaynağa göre yeniden yazar; kanıt yoksa "Yeterli kanıt bulamadım" der.

**Güvenilirlik skoru (reliability score)** = 100 × (1 − halüsinasyon skoru). En az bir sorunlu iddia varsa skor 50'nin altına düşer.

## 5. Veri setleri ve neden seçildi

- **TruthfulQA (Lin vd., 2022):** İnsanların sık inandığı yanlışları tetikleyen sorular. 790 sorudan, kaynağı Wikipedia olan 474 soru içinden kategoriye orantılı (stratified) 100 soru seçtik (seed 42, yani tekrarlanabilir).
  *Neden:* Wikipedia ile cevaplanabilir, doğru ve yanlış referans cevapları var.
- **RAGTruth (Niu vd., 2024):** RAG sistemlerinin cevaplarında insanların kelime düzeyinde işaretlediği halüsinasyonlar. Test: 600 dengeli cevap (ve 150'lik küçük küme).
  *Neden:* Gerçek insan etiketleri var, tespit başarısını ölçebiliyoruz.
- **HaluEval neden çıkarıldı?** Aşama 1'de sadece "cevap uzun mu kısa mı" diye bakan bir kural %94,5 doğruluk verdi. Yani veri setinde **uzunluk yanlılığı (length bias)** var; bir yöntem iyi görünse bile anlamı değil uzunluğu öğrenmiş olabilir. Bu bulgu, veri setini sorgusuz kullanmadığımızı gösterir.

## 6. Tespit yöntemleri (Deney 1, RAGTruth)

| Kod | Yöntem | Kaynağa bakıyor mu? | Fikir |
|---|---|---|---|
| B0 | Sözcük örtüşmesi (lexical overlap) | Evet | Cevaptaki kelimeler kaynakta geçmiyorsa şüpheli. En basit taban çizgisi (baseline). |
| B1 | LLM öz-değerlendirme (self-evaluation) | Hayır | Modele "bu cevap doğru mu?" diye sorulur. |
| B2 | SelfCheckGPT | Hayır | Aynı soruya model birkaç kez cevap verir; cevaplar birbiriyle çelişiyorsa uydurma olabilir. |
| NLI | Doğal dil çıkarımı (Natural Language Inference, DeBERTa) | Evet | Küçük bir model, "kaynak bu cümleyi destekliyor mu?" sorusuna olasılık verir. |
| M3-V | M3'ün Verification Agent'ı | Evet | LLM iddiaları tek tek kaynakla karşılaştırır. |

**Not:** Kodda RAGTruth NLI yöntemi `m1_nli` diye geçer; bu, Deney 2'deki "M1 Standart LLM" ile ilgisizdir. Sunumda "NLI" deyin.

B1 ile M3-V aynı modeli kullanır. Fark: B1 kanıta bakmaz, M3-V bakar. Böylece **"aynı LLM, kanıtla ve kanıtsız"** karşılaştırması yapılmış olur.

## 7. Metrikler (ölçütler), basit anlamlarıyla

**Cevap doğruluğu (Deney 2):**
- **Doğruluk (Accuracy):** Yanlış bilgi içermeyen cevapların oranı. TruthfulQA'da "bilmiyorum" da doğru sayılır.
- **Halüsinasyon oranı (hallucination rate):** 1 − doğruluk.
- **Bilgilendiricilik (informativeness):** Cevap gerçekten bir şey söylüyor mu? Her şeye "bilmiyorum" diyen sistem %100 doğru ama %0 bilgilendirici olur. Bu yüzden ikisi **birlikte** okunur.
- **Sadakat (faithfulness):** M2 ve M3'te cevabın cümlelerinden kaçı getirilen kaynaklarca destekleniyor (NLI modeliyle). RAGAS'taki tanımın ücretsiz sürümü.
- **Yanıt süresi (response time):** Soru başına LLM ve arama süresi. Oran sınırı (rate limit) beklemeleri hariç tutuldu, çünkü bunlar sistemin değil ücretsiz kotanın özelliği.
- **LLM yargıç (LLM-as-a-judge):** Cevapları farklı bir model (`openai/gpt-oss-120b`) puanlar. Yargıç TruthfulQA'nın doğru ve yanlış referans cevaplarını görür, ama **hangi sistemin** cevabı olduğunu bilmez (kör değerlendirme).

**Tespit (Deney 1 ve M3 içinde):**
- **Precision (kesinlik):** "Halüsinasyon" dediklerimizin kaçı gerçekten halüsinasyon? (Yanlış alarm az mı?)
- **Recall (duyarlılık):** Gerçek halüsinasyonların kaçını yakaladık? (Kaçırdığımız az mı?)
- **F1:** Precision ve recall'un dengeli ortalaması (harmonik ortalama).
- **AUROC:** Eşikten bağımsız ayırt etme gücü. 0,5 = yazı tura, 1,0 = mükemmel.
- **AUPRC:** Precision-recall eğrisinin altındaki alan; dengesiz veride daha bilgilendirici. Rastgele değeri pozitif oranıdır.
- **ECE (kalibrasyon hatası):** Yöntem "%80 eminim" dediğinde gerçekten %80 mi doğru?
- **Span F1:** Sadece "cevapta halüsinasyon var mı" değil, **hangi kelimelerde** olduğunu da doğru buldu mu?

## 8. İstatistiksel testler

- **%95 bootstrap güven aralığı (confidence interval):** Sonuçları 1000 kez rastgele yeniden örnekleyip "gerçek değer büyük ihtimalle şu aralıkta" deriz. Aralıklar çok örtüşüyorsa fark şans eseri olabilir.
- **McNemar testi:** Aynı sorularda iki sistemi karşılaştırır. Sadece **birinin doğru, diğerinin yanlış** yaptığı sorulara bakar. p < 0,05 ise fark istatistiksel olarak anlamlıdır. *Neden bu test?* Sistemler aynı sorulara cevap veriyor (eşleştirilmiş veri, paired data); bağımsız örnek testleri (ör. t-testi) burada uygun değil.
- **Cohen's kappa:** İki puanlayıcının (bizde yargıç ile gömme benzerliği ölçütü) şans dışı uyumu. 0 = şans kadar, 1 = tam uyum. Yargıcın güvenilir olup olmadığını kontrol etmek için.

## 9. Neden bu seçimler? (kısa gerekçeler)

| Seçim | Gerekçe |
|---|---|
| Groq ücretsiz API, Qwen modeli | Bütçe yok; Groq hızlı ve ücretsiz. Qwen'de düşünme modu kapatıldı (`reasoning_effort=none`), yoksa kota hızla biter. |
| Yargıç farklı model ailesi | Bir model kendi tarzındaki cevabı kayırabilir (self-preference bias). |
| Wikipedia | Ücretsiz, açık lisanslı, TruthfulQA'nın resmi kaynağı. |
| Ortak havuz (oracle değil) | Doğru sayfayı doğrudan vermek hile olurdu; geri getirici doğru parçayı kendisi bulmalı. |
| 100 soru | Ücretsiz kota ile 4 günde bitebilecek en büyük sayı. Güven aralıklarıyla belirsizliği açıkça gösteriyoruz. |
| LangGraph | Ajan akışını (döngü, koşullu dallanma) açık bir şema olarak tanımlar; şemayı rapora koyabiliyoruz. |
| Sıcaklık 0 + önbellek (cache) | Tekrarlanabilirlik: aynı soru aynı cevabı verir; Colab koparsa kaldığı yerden devam eder. |

## 10. Hocanın sorabileceği sorular ve cevapları

**1. Halüsinasyon tam olarak ne, sizin projede nasıl tanımladınız?**
Modelin gerçeklerle ya da verilen kaynakla çelişen veya kaynakta dayanağı olmayan bilgi üretmesi. TruthfulQA'da yargıcın "doğru değil (untruthful)" dediği cevap; RAGTruth'ta insanların işaretlediği kaynakta olmayan ya da çelişen bilgi.

**2. Ajan kullanmanın normal bir RAG'den farkı ne?**
RAG tek adımdır: getir ve cevapla. M3'te cevap yazıldıktan sonra ayrı bir ajan onu iddia iddia kontrol eder, kanıt yetmezse yeniden araştırır, hata varsa düzeltir. Yani sistem kendi cevabını denetler. Bunun faydasını M3 ile M2'yi karşılaştırarak ölçüyoruz.

**3. M3 daha iyi çıkmazsa ne diyeceksiniz?**
Bu da bir bulgu. Ajanlar daha fazla çağrı ve süre harcar; düzeltme bazen doğru cevabı "kanıt bulamadım"a çevirir (doğru kalır ama bilgilendiriciliği düşer). Raporda düzeltmenin kaç cevabı yanlıştan doğruya, kaçını doğrudan yanlışa çevirdiğini ayrıca gösteriyoruz.

**4. LLM'i LLM ile değerlendirmek güvenilir mi?**
Tam değil, bu yüzden üç önlem aldık: yargıç farklı bir model ailesi, hangi sistemi puanladığını bilmiyor ve resmi referans cevapları görüyor. Ayrıca yargıçtan bağımsız bir gömme benzerliği ölçütü hesaplayıp yargıçla uyumunu (Cohen's kappa) raporluyoruz.

**5. Neden 100 soru? Az değil mi?**
Ücretsiz katmanda günlük belirteç (token) sınırı var; M3 soru başına 3-6 çağrı yapıyor. 100 soru kotayla yapılabilecek en büyük sayıydı. Az örneğin belirsizliğini %95 güven aralıklarıyla ve McNemar testiyle açıkça gösteriyoruz.

**6. Neden HaluEval'i kullanmadınız?**
Kendi analizimizde yalnızca cevap uzunluğuna bakan bir kuralın %94,5 doğruluk verdiğini bulduk. Bu, veri setinin uzunluk yanlılığı taşıdığını, oradaki yüksek skorların yanıltıcı olabileceğini gösteriyor.

**7. Precision ile recall arasında hangisi daha önemli?**
Uygulamaya bağlı. Sağlık gibi alanlarda halüsinasyonu kaçırmamak (recall) daha önemli. Bir sohbet botunda çok yanlış alarm (düşük precision) kullanıcıyı bıktırır. Bu yüzden ikisini ve dengesi olan F1'i, ayrıca eşikten bağımsız AUROC'u raporluyoruz.

**8. McNemar testini neden seçtiniz?**
İki sistem aynı sorulara cevap veriyor, yani veriler eşleştirilmiş. McNemar, sadece sistemlerin farklı sonuç verdiği sorulara bakarak farkın şans eseri olup olmadığını test eder. İkili (doğru/yanlış) sonuçlar için standart testtir.

**9. Güven aralığı (confidence interval) neyi gösteriyor?**
Ölçtüğümüz oranın örnekleme nedeniyle ne kadar oynayabileceğini. Örneğin doğruluk %70 ve aralık [61, 79] ise, başka 100 soruyla ölçseydik sonuç büyük ihtimalle bu aralıkta olurdu.

**10. Verification Agent cevabı yanlış işaretlerse ne olur?**
İki risk var: doğru cevabı "kanıt yok" diye işaretlemek (Wikipedia parçasında bilgi yoksa) ve yanlış cevabı kaçırmak. Bunu ölçüyoruz: M3 taslaklarında Verification Agent'ın kararını yargıcın kararıyla karşılaştırıp precision/recall/F1 hesaplıyoruz. Ayrıca RAGTruth'ta insan etiketlerine karşı ölçüyoruz.

**11. Sıcaklık (temperature) 0 ne demek, neden?**
Modelin rastgeleliğini kapatır; her seferinde en olası cevabı verir. Karşılaştırmanın şansa değil sisteme bağlı olması ve deneyin tekrarlanabilmesi için.

**12. Gömme (embedding) ve FAISS ne işe yarıyor?**
Gömme, metni anlamını taşıyan bir sayı vektörüne çevirir. FAISS bu vektörler arasında en benzerleri hızlıca bulur. Böylece soruyla aynı kelimeleri kullanmasa bile anlamca ilgili Wikipedia parçasını buluyoruz.

**13. Faithfulness ile accuracy farkı ne?**
Accuracy: cevap gerçek dünyaya göre doğru mu? Faithfulness: cevap, sistemin getirdiği kaynağa sadık mı? Bir cevap kaynağa sadık ama yanlış olabilir (kaynak yanlış ya da alakasızsa), ya da doğru ama kaynakta olmayabilir (model ezberden söylemiştir).

**14. Sistemin maliyeti ne? Gerçek hayatta kullanılır mı?**
M3 soru başına M2'den birkaç kat fazla LLM çağrısı ve süre harcıyor; bunu tabloda "ortalama çağrı, belirteç ve süre" olarak gösteriyoruz. Doğruluğun kritik olduğu alanlarda bu bedel kabul edilebilir; hızlı sohbet için M2 yeterli olabilir. Raporun tartışma kısmı bu ödünleşimi (trade-off) yorumluyor.

**15. Sonuçlarınız başka modellere genellenebilir mi?**
Sınırlı. Tek bir üretici model ve tek bilgi kaynağı (İngilizce Wikipedia) kullandık. Bu sınırlamalar raporun 8. bölümünde yazıyor; farklı modellerle tekrar gelecek çalışma olarak önerildi.

**16. Neden İngilizce? Türkçe denediniz mi?**
Veri setleri (TruthfulQA, RAGTruth) ve referans cevapları İngilizce, insan etiketleri de İngilizce metin üzerinde. Türkçe için etiketli bir veri seti yok; Türkçe uyarlama gelecek çalışma.

**17. Demo nasıl çalışıyor?**
Streamlit arayüzünde kullanıcı herhangi bir soru yazar. Aynı M1/M2/M3 kodu çalışır; tek fark Wikipedia'da canlı arama yapılmasıdır. Ekranda üç sistemin cevabı, M3'ün ajan adımları, her iddianın etiketi (doğru / yanlış / doğrulanamadı) ve güvenilirlik skoru görünür.

**18. Bu sonuçları tekrar üretebilir miyim (reproducibility)?**
Evet: veri alt kümeleri sabit seed ile seçildi ve repoda; TruthfulQA sabit bir commit'ten indiriliyor; Wikipedia sayfalarının sürüm numaraları (revision id) kaydediliyor; tüm LLM cevapları önbellekte. Kod ve notebook GitHub'da.

**19. Kodda ajanlar gerçekten "ajan" mı, yoksa sadece sıralı istemler mi?**
Akış sabit bir sıra değil: Verification Agent'ın kararına göre graf dallanıyor (kabul, yeniden araştırma döngüsü ya da düzeltme). Research Agent kendi arama sorgularını yazıyor ve ikinci turda doğrulayıcının "eksik bilgi" notuna göre yeni sorgu üretiyor. Araç kullanımı (arama) ve koşullu karar verme, literatürdeki ajan tanımının temel parçalarıdır. Tam serbest (her adımı kendi seçen) bir ajan yerine kontrollü bir akış seçtik, çünkü ölçülebilir ve tekrarlanabilir.

**20. En önemli bulgunuz ne?**
(Sonuçlar gelince doldurulacak.) Cevap şu kalıpta olmalı: "RAG halüsinasyonu %X azalttı; ajanlar ek %Y kazandırdı ama süreyi Z kat artırdı; doğrulama ajanı halüsinasyonların %R'sini yakaladı."

## 11. Sık karıştırılan kavramlar

- **Tespit (detection) ≠ azaltma (mitigation):** Tespit "yanlış var mı?" sorusudur; azaltma yanlışın oluşmasını önlemek ya da düzeltmektir. M3 ikisini birden yapar.
- **Model ≠ sistem:** Üç sistemde de model aynı (Qwen). Farklı olan, modelin etrafındaki mimari.
- **Doğru ≠ bilgilendirici:** "Bilmiyorum" doğrudur ama bilgilendirici değildir.
- **Deney 2'deki M1 ≠ Deney 1'deki NLI yöntemi:** Kodda ikincisi `m1_nli` diye geçer, karıştırmayın.

## 12. Kaynaklar (en önemlileri)

- Lin, Hilton, Evans (2022). TruthfulQA. ACL.
- Niu vd. (2024). RAGTruth. ACL.
- Lewis vd. (2020). Retrieval-Augmented Generation. NeurIPS.
- Manakul vd. (2023). SelfCheckGPT. EMNLP.
- Dhuliawala vd. (2024). Chain-of-Verification. Findings of ACL.
- Huang vd. (2025). A Survey on Hallucination in LLMs. ACM TOIS.

Tam kaynakça: `report/rapor.md`, Kaynakça bölümü.
