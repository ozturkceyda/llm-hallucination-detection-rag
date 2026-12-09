# Sunum taslağı (12 slayt, ~12-15 dakika)

**Başlık:** LLM'lerde Halüsinasyon Tespiti ve Azaltılması: RAG ve Multi-Agent Mimarilerinin Karşılaştırmalı Analizi

Her slayt için: ekranda ne olacak, hangi görsel kullanılacak ve konuşmacı notu. Sayılar `report/sonuc_tablolari.md`
dosyasından alınır (deneyler bitince otomatik dolar). `[...]` olan yerler sonuçlar gelince doldurulur.
Konuşma süresi önerisi parantez içinde.

---

### Slayt 1. Başlık (0,5 dk)
- Proje başlığı (Türkçe + İngilizce), ders adı, grup üyeleri, tarih.
- **Görsel:** yok ya da küçük bir mimari şeması.
- **Not:** "Büyük dil modellerinin uydurma bilgi üretmesini tespit edip azaltan üç sistemi karşılaştırdık."

### Slayt 2. Problem: LLM halüsinasyonu (1 dk)
- LLM'ler akıcı ama yanlış ya da kaynakta olmayan bilgi üretebilir: **halüsinasyon** (hallucination).
- İki tür: gerçeklerle çelişme (factuality) ve verilen kaynakla çelişme (faithfulness) (Huang vd., 2025).
- Örnek: TruthfulQA'dan bir soru ve bir modelin yaygın yanlışı tekrarlayan cevabı (demo ya da 03 notebook'undan gerçek örnek).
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

### Slayt 9. Sonuç 1: Cevap doğruluğu (TruthfulQA) (1,5 dk)
- **Görsel:** `report/figures/tqa_rates.png` (doğruluk, halüsinasyon, bilgilendiricilik; üç sistem).
- Ana tablo: `sonuc_tablolari.md` → "Deney 2: Ana sonuç tablosu".
- [M1 → M2 farkı: ... (p = ...)] [M2 → M3 farkı: ... (p = ...)]
- **Not:** Adversarial sorulardaki farkı ayrıca söyle (`rapor_soru_turu.png`).

### Slayt 10. Sonuç 2: Tespit ve düzeltme (1,5 dk)
- **Görsel:** `report/figures/rapor_tespit_kucuk.png` (RAGTruth, Verification Agent yeşil, diğerleri gri).
- Kaynakla doğrulama (Verification Agent) vs. kaynaksız öz-değerlendirme (B1): [F1 ... vs ...].
- Correction Agent: [yanlıştan doğruya ..., doğrudan yanlışa ..., "kanıt yok" diyen ...].
- Maliyet: [M3 soru başına ... LLM çağrısı, medyan ... sn] (`tqa_latency.png`, `rapor_maliyet.png`).

### Slayt 11. Canlı demo (2 dk)
- Colab'da `notebooks/04_demo.ipynb` → bağlantıyı aç → Türkçe örnek soru: "Karpuz çekirdeği yutarsanız ne olur?"
- Soru Türkçe sorulur; sistem İngilizceye çevirip deneydeki akışı çalıştırır, cevabı ve iddiaları Türkçe gösterir
  (altında doğrulanan İngilizce aslı da görünür). Hoca sorarsa: deneyler İngilizce veri setleriyle yapıldı.
- Göster: ajan adımları, renkli iddialar (yeşil/kırmızı/gri) ve kaynakları, güvenilirlik skoru, M1/M2/M3 karşılaştırma sekmesi.
- **Yedek plan:** İnternet ya da kota sorunu olursa önceden alınmış ekran görüntüleri / kısa ekran kaydı.
- **Not:** Sunumdan önce göstereceğin soruları bir kez çalıştır; cevaplar önbellekten anında gelir.

### Slayt 12. Sonuç, sınırlamalar ve gelecek çalışma (1 dk)
- Üç araştırma sorusunun tek cümlelik cevapları.
- Sınırlamalar: 100 soru, LLM yargıç, tek model ailesi, doğrulayıcı = üretici model.
- Gelecek: farklı doğrulayıcı model, Türkçe sorular, web araması, ajanlar arası tartışma.
- Kod: GitHub deposu. Teşekkürler + sorular.

---

## Sorulabilecek sorular (hazırlık)
- **Neden LLM yargıç, insan değil?** 400 cevabı insanlarla puanlamak bu sürede mümkün değildi; yargıcı farklı bir model
  ailesinden seçtik, kör puanlattık ve gömme benzerliğiyle çapraz kontrol ettik (Cohen kappa).
- **M3 "bilmiyorum" diyerek mi doğruluk kazanıyor?** Bilgilendiricilik ve çekimser oranı tabloda ayrıca var.
- **Neden bu model?** Ücretsiz Groq katmanında çalışan, düşünme modu kapatılabilen güncel bir açık model; üç sistemde aynı.
- **Ajanlar gerçekten "ajan" mı?** Her biri ayrı rol ve istemle çalışır; akış doğrulama sonucuna göre dallanır (koşullu
  kenarlar), gerekirse geri döner (yeniden araştırma döngüsü). LangGraph StateGraph ile kurulmuştur.
