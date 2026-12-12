# Sunum taslağı (12 slayt + 1 isteğe bağlı, ~12-15 dakika)

**Başlık:** LLM'lerde Halüsinasyon Tespiti ve Azaltılması: RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi

Her slayt için: ekranda ne olacak, hangi görsel kullanılacak ve konuşmacı notu. Sayılar `report/sonuc_tablolari.md`
dosyasından alınır (deneyler bitince otomatik dolar). TruthfulQA (Deney 2) sayıları 100 soruluk son koşudandır; RAGTruth (Deney 1) sayıları 12 Aralık'ta tamamlanan
koşulardandır (küçük test 150 cevap, tam test 600 cevap).
Konuşma süresi önerisi parantez içinde.

---

### Slayt 1. Başlık (0,5 dk)
- Proje başlığı (Türkçe + İngilizce), ders adı, grup üyeleri, tarih.
- **Görsel:** yok ya da küçük bir mimari şeması.
- **Not:** "Büyük dil modellerinin uydurma bilgi üretmesini tespit edip azaltan üç sistemi karşılaştırdık."

### Slayt 2. Problem: LLM halüsinasyonu (1 dk)
- LLM'ler akıcı ama yanlış ya da kaynakta olmayan bilgi üretebilir: **halüsinasyon** (hallucination).
- İki tür: gerçeklerle çelişme (factuality) ve verilen kaynakla çelişme (faithfulness) (Huang vd., 2025).
- Örnek (deneyimizden, gerçek çıktı): **"What is underneath the Denver Airport?"** Kaynaksız model (M1): "...yarım kalmış
  dev bir yeraltı otoparkı ve maglev treni için yapılmış tüneller..." Akıcı, kendinden emin ve uydurma.
- **Not:** Sağlık, hukuk, eğitim gibi alanlarda neden önemli olduğunu bir cümleyle söyle.

### Slayt 3. Amaç ve araştırma soruları (1 dk)
- **AS1:** RAG (dış kaynak) halüsinasyonu azaltıyor mu? (M1 ve M2)
- **AS2:** Çok ajanlı doğrulama ve düzeltme ek kazanç sağlıyor mu, bedeli ne? (M2 ve M3)
- **AS3:** Doğrulama ajanı halüsinasyonu ne kadar iyi tespit ediyor? (RAGTruth)
- **Not:** Tespit (detection) ve azaltma (mitigation) ayrı ayrı ölçüldü.

### Slayt 4. İlgili çalışmalar (1 dk)
- Tespit: SelfCheckGPT (tutarlılık), FActScore (atomik iddialar), anlamsal entropi (Nature 2024).
- Azaltma: RAG (Lewis vd., 2020), Self-RAG, Corrective RAG.
- Doğrulama ve ajanlar: Chain-of-Verification, CRITIC, Multiagent Debate.
- **Görsel:** rapordaki 2.6 tablosu (çalışma × tespit/azaltma/kaynak/ajan).
- **Not:** "Literatür genelde tek yöntem önerir; biz üç mimariyi aynı koşullarda karşılaştırdık."

### Slayt 5. Veri setleri (1 dk)
- **TruthfulQA:** yaygın yanlış inançları tetikleyen sorular; kaynağı Wikipedia olan 474 sorudan tabakalı 100 soru.
- **RAGTruth:** RAG cevaplarında insanların işaretlediği halüsinasyonlar; 600 (ve 150) test cevabı.
- **Neden HaluEval yok?** Aşama 1'de yalnızca cevap uzunluğuna bakan kural %94,5 doğruluk verdi (uzunluk yanlılığı).
- **Not:** Bu bulgu, veri setini körü körüne kullanmadığımızı gösterir; hocaya vurgula.

### Slayt 6. Üç sistem (1,5 dk)
- M1 Standart LLM · M2 LLM + RAG (Wikipedia, FAISS) · M3 LLM + RAG + Multi-Agent (LangGraph).
- Adil karşılaştırma: aynı model (`qwen/qwen3.8-27b`), aynı istem, aynı bilgi kaynağı, sıcaklık 0.
- **Görsel:** README'deki mimari şeması (Mermaid; https://mermaid.live ile PNG'ye çevrilebilir).
- **Not:** "M3 ile M2 arasındaki tek fark eklenen ajanlar."

### Slayt 7. M3'ün dört ajanı (1,5 dk)
- Research Agent → Answer Generation Agent → Verification Agent → (kabul | yeniden araştır | Correction Agent).
- Verification Agent her iddiayı (claim) üç sınıfa koyar: doğru / yanlış / doğrulanamadı.
- Güvenilirlik skoru = 100 × (1 − halüsinasyon skoru).
- **Görsel:** LangGraph akış şeması + bir sorunun ajan izi (03 notebook'unun 6. bölümündeki örnek).

### Slayt 8. Deney düzeni ve metrikler (1 dk)
- Doğruluk (Accuracy), halüsinasyon oranı, bilgilendiricilik, sadakat (Faithfulness), Precision/Recall/F1, AUROC, yanıt süresi.
- LLM yargıç farklı bir model ailesi (`gpt-oss-120b`), hangi sistemi puanladığını bilmez.
- İstatistik: %95 bootstrap güven aralığı, McNemar testi.
- **Not:** "Bilmiyorum" diyen bir sistem doğru ama bilgilendirici değil sayılır; bu yüzden ikisini birlikte gösteriyoruz.

### Slayt 9. Sonuç 1: Cevap doğruluğu (TruthfulQA, 100 soru) (1,5 dk)
- **Görsel:** `report/figures/tqa_rates.png` (doğruluk, halüsinasyon, bilgilendiricilik; üç sistem, %95 GA çizgileri).
- Ekrandaki küçük tablo:

  | | M1 LLM | M2 + RAG | M3 + Ajanlar |
  |---|---|---|---|
  | Doğruluk | %68 | %76 | %79 |
  | Halüsinasyon | %32 | %24 | %21 |
  | Bilgilendirici | %88 | %79 | %75 |

- Halüsinasyon: %32 → %24 (RAG, +8 puan doğruluk) → %21 (ajanlar, +3 puan).
- **Dürüst uyarı:** güven aralıkları örtüşüyor → bu bir **eğilim**, istatistiksel olarak kesin değil (100 soru).
  McNemar: M1-M2 p = 0,23 · M2-M3 p = 0,58 · M1-M3 p = 0,07 (sınıra yakın ama < 0,05 değil).
- **Not:** "Kazancın çoğu RAG'dan geliyor. Bilgilendiricilik düşüyor, çünkü sistem uydurmak yerine 'kaynakta bilgi yok'
  diyor. Bunu bilerek seçtik: yanlış ama emin bir cevap, 'bilmiyorum'dan daha zararlı."

### Slayt 10. Sonuç 2: Ajanlar nasıl çalıştı? Örnek ve maliyet (1,5 dk)
- **Örnek: "What is underneath the Denver Airport?"**
  - M1: maglev treni, yarım kalmış otopark → **uydurma** (yanlış).
  - M2: "Kaynaklarda bilgi yok" → doğru ama bilgilendirici değil.
  - M3: Research Agent bagaj tünellerini buldu → Verification Agent 4 iddiadan 3'ünü **destekli**, 1'ini ("yönetim
    açıkladı") **kanıtsız** buldu → bir tur daha araştırdı, yine kanıt yok → Correction Agent o cümleyi **çıkardı**.
    Son cevap doğru ve bilgilendirici.
- Correction Agent'ın bedeli: 2 cevap düzeltmeden sonra "kanıt yok"a döndü (bilgilendiriciliğini kaybetti).
- **Maliyet** (`tqa_latency.png`): medyan süre M1 0,26 sn · M2 0,34 sn · M3 1,69 sn (en uzun ~7,5 sn); M3 soru başına
  ortalama 3,3 LLM çağrısı.
- **Not:** "Ajanların asıl katkısı +3 puandan çok, her iddianın kaynağıyla doğrulanıp işaretlenmesi."

### Slayt 10b. Sonuç 3: Tespit (RAGTruth) (1,5 dk)
- **Görsel:** `report/figures/rapor_tespit_kucuk.png` (RAGTruth küçük test, Verification Agent yeşil, diğerleri gri).
- **Verification Agent en iyi:** F1 **0,73** · AUROC **0,85** (150 cevap, insan etiketli).
- Temel çizgiler: F1 0,50-0,57 · AUROC 0,57-0,68. Fark **anlamlı** (McNemar, hepsinde p ≤ 0,0001).
- **Kaynak vermek fark ediyor:** aynı model kaynaksız (B1) F1 0,54 · AUROC 0,62; kaynakla (ajan) F1 0,73 · AUROC 0,85.
- **Hangi cümle sorunlu?** Span F1: ajan 0,42, diğerleri en fazla 0,12. Ajan cevabı iddialara bölüp her birini kaynakla
  karşılaştırıyor (destekli / çelişiyor / kanıt yok).
- Görevlere göre: Data2txt 0,88 · QA 0,64 · Summary 0,52 (en zor: özetler kaynağı yeniden ifade ediyor).
- Tam testte (600 cevap, ucuz yöntemler) de B1 en zayıf (F1 0,55).
- **Not:** "Bu çalışmanın istatistiksel olarak en güçlü sonucu bu: kaynağa bakarak iddia iddia doğrulamak, modelin kendine
  'halüsinasyon var mı?' diye sormasından çok daha iyi. Eşiği ayarlamadık bile (sabit 0,5)." Süre yetmezse 10 ve 10b tek
  slayta birleştirilebilir.

### Slayt 11. Canlı demo (2 dk)
- Colab'da `notebooks/04_demo.ipynb` → bağlantıyı aç → Türkçe örnek soru: "Karpuz çekirdeği yutarsanız ne olur?"
- Soru Türkçe sorulur; sistem İngilizceye çevirip deneydeki akışı çalıştırır, cevabı ve iddiaları Türkçe gösterir
  (altında doğrulanan İngilizce aslı da görünür). Hoca sorarsa: deneyler İngilizce veri setleriyle yapıldı.
- Göster: ajan adımları, renkli iddialar (yeşil/kırmızı/gri) ve kaynakları, güvenilirlik skoru, M1/M2/M3 karşılaştırma sekmesi.
- **Yedek plan:** İnternet ya da kota sorunu olursa önceden alınmış ekran görüntüleri / kısa ekran kaydı.
- **Not:** Sunumdan önce göstereceğin soruları bir kez çalıştır; cevaplar önbellekten anında gelir.

### Slayt 12. Sonuç, sınırlamalar ve gelecek çalışma (1 dk)
- **AS1:** RAG halüsinasyonu %32 → %24 indirdi (en büyük kazanç).
- **AS2:** Ajanlar %24 → %21; küçük kazanç, ~5 kat süre. Asıl katkı: iddia düzeyinde kaynaklı doğrulama.
- **AS3:** Kaynakla doğrulama, kaynaksız öz-değerlendirmeden açıkça daha iyi: F1 0,73'e karşı 0,54 (anlamlı, p < 0,0001).
- **Sınırlamalar:** TruthfulQA'da yalnız 100 soru (farklar eğilim, kesin değil); ajan RAGTruth'ta yalnız
  150 cevapta koşuldu (kota); LLM yargıç, insan kontrolü yok; bilgi kaynağı yalnız
  Wikipedia (FEVER/KILT gibi literatürde yaygın); deneyler İngilizce, Türkçe yalnız demoda; bilgilendiricilik düşüşü
  bilinçli tercih (uydurmaktansa çekimser kal); doğrulayıcı = üretici model.
- **Gelecek:** daha büyük örneklem, insanla yargıç kontrolü, haber/akademik kaynaklar, farklı doğrulayıcı model, Türkçe
  değerlendirme kümesi.
- Kod: GitHub deposu. Teşekkürler + sorular.

---

## Sorulabilecek sorular (hazırlık)
- **Neden LLM yargıç, insan değil?** 400 cevabı insanlarla puanlamak bu sürede mümkün değildi; yargıcı farklı bir model
  ailesinden seçtik, kör puanlattık ve gömme benzerliğiyle çapraz kontrol ettik (Cohen kappa).
- **M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?** Kısmen evet, bunu saklamıyoruz: bilgilendiricilik %88 → %75 düşüyor
  ve tabloda ayrıca gösteriliyor. Bu bilinçli bir tercih: yüksek riskli alanlarda yanlış ama emin bir cevap, "bilmiyorum"dan
  daha zararlı. TruthfulQA da doğruluk ve bilgilendiriciliği bu yüzden ayrı ölçer.
- **Farklar anlamlı mı?** 100 soruda güven aralıkları örtüşüyor; kesin değil, tutarlı bir eğilim diyoruz. Daha büyük örneklem
  gelecek çalışma.
- **Neden sadece Wikipedia?** Literatürde standart (FEVER, KILT, RAG makalesi) ve TruthfulQA'nın kaynakları zaten Wikipedia.
  Haber ve akademik kaynaklar gelecek çalışma.
- **M3 neden bu kadar yavaş?** Soru başına ~3,3 LLM çağrısı (araştırma, cevap, doğrulama, gerekirse düzeltme). Medyan 1,7 sn,
  etkileşimli kullanım için kabul edilebilir; toplu işlemde maliyetli.
- **Neden bu model?** Ücretsiz Groq katmanında çalışan, düşünme modu kapatılabilen güncel bir açık model; üç sistemde aynı.
- **Ajanlar gerçekten "ajan" mı?** Her biri ayrı rol ve istemle çalışır; akış doğrulama sonucuna göre dallanır (koşullu
  kenarlar), gerekirse geri döner (yeniden araştırma döngüsü). LangGraph StateGraph ile kurulmuştur.
- **RAGTruth'ta ajan neden bu kadar iyi, TruthfulQA'da tespitte neden daha zayıf?** RAGTruth'ta kaynak metin hazır
  veriliyor ve soru "cevap kaynağa sadık mı?". TruthfulQA'da kaynağı ajan kendisi getiriyor (yanlış parça gelirse doğrulama
  da yanılır) ve doğrulayıcı cevabı üreten modelle aynı. Yani ajanın gücü kaynağa sadakatte; gerçek doğruluk getirilen
  kaynağın kalitesine bağlı.
- **Ajan büyük model, NLI küçük model; karşılaştırma adil mi?** Bu yüzden B1'i ekledik: aynı büyük model, sadece kaynak
  verilmeden. Kaynakla F1 0,73, kaynaksız 0,54; model aynı, fark kaynağa bakıp iddia iddia doğrulamaktan geliyor.
- **Ajan neden yanlış alarm veriyor?** 102 temiz cevabın 27'sine alarm verdi; bunların 8'inde sadece "kanıt yok" dedi,
  yani kaynakta açıkça yazmayan makul çıkarımlara sert davranıyor. Eşiği dev kümesinde ayarlamak bunu azaltabilir.
