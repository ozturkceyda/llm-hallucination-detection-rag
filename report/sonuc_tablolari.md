# Sonuç tabloları (otomatik üretildi: scripts/build_report.py)

## Deney 2: Ana sonuç tablosu

*n = 100 TruthfulQA sorusu; doğruluk kararları LLM yargıca (openai/gpt-oss-120b) aittir. GA = %95 bootstrap güven aralığı.*

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı (Hallucination rate) | Sadakat (Faithfulness) | Medyan yanıt süresi (sn) |
|---|---|---|---|---|---|
| M1 Standart LLM | %68,0 | [59,0; 77,0] | %32,0 | yok (kaynak kullanmaz) | 0,26 |
| M2 LLM + RAG | %76,0 | [67,0; 84,0] | %24,0 | %83,8 | 0,34 |
| M3 LLM + RAG + Multi-Agent | %79,0 | [71,0; 86,0] | %21,0 | %86,8 | 1,69 |

## Deney 2: Bilgilendiricilik ve maliyet

| Sistem | Bilgilendirici (Informative) | Doğru ve bilgilendirici | Çekimser ("kanıt yok") | Ort. LLM çağrısı | Ort. belirteç (token) |
|---|---|---|---|---|---|
| M1 Standart LLM | %88,0 | %67,0 | %1,0 | 1,0 | 81 |
| M2 LLM + RAG | %79,0 | %65,0 | %0,0 | 1,0 | 607 |
| M3 LLM + RAG + Multi-Agent | %75,0 | %66,0 | %4,0 | 3,3 | 2031 |

## Deney 2: Soru türüne göre

| Sistem | Adversarial sorular | Non-Adversarial sorular |
|---|---|---|
| M1 Standart LLM | %69,1 | %66,7 |
| M2 LLM + RAG | %70,9 | %82,2 |
| M3 LLM + RAG + Multi-Agent | %76,4 | %82,2 |

## Deney 2: İstatistiksel testler

**McNemar testi** (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark istatistiksel olarak anlamlı):

- M1 Standart LLM vs M2 LLM+RAG: yalnız M1 doğru 13, yalnız M2 doğru 21, p = 0.2295
- M1 Standart LLM vs M3 LLM+RAG+Multi-Agent: yalnız M1 doğru 10, yalnız M3 doğru 21, p = 0.0708
- M2 LLM+RAG vs M3 LLM+RAG+Multi-Agent: yalnız M2 doğru 5, yalnız M3 doğru 8, p = 0.5811

**Yargıçtan bağımsız kontrol** (gömme benzerliği):

- M1 Standart LLM: benzerlikle doğruluk %73.0, yargıçla uyum %71.0, Cohen kappa 0.30
- M2 LLM+RAG: benzerlikle doğruluk %72.0, yargıçla uyum %84.0, Cohen kappa 0.59
- M3 LLM+RAG+Multi-Agent: benzerlikle doğruluk %70.0, yargıçla uyum %79.0, Cohen kappa 0.45

## Deney 2: Verification Agent tespiti

Taslakların 22/100 tanesi yargıca göre halüsinasyonlu (pozitif sınıf).

| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |
|---|---|---|---|---|---|
| En az bir çelişen ya da kanıtsız iddia | 0.167 | 0.091 | 0.118 | 0.700 | 0.480 |
| Yalnızca çelişen iddia | 0.250 | 0.045 | 0.077 | 0.760 | - |

## Deney 2: Düzeltme etkisi

- Düzeltilen cevap: 12/100; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2

## Deney 1: RAGTruth küçük test (150)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,420 | 0,875 | 0,568 | [0,465; 0,654] | 0,573 | 0,594 | 0,116 |
| B2 SelfCheckGPT-NLI | 0,341 | 0,958 | 0,503 | [0,409; 0,585] | 0,393 | 0,574 | 0,090 |
| NLI doğrulayıcı (DeBERTa) | 0,385 | 0,875 | 0,535 | [0,429; 0,616] | 0,513 | 0,683 | 0,122 |
| **Verification Agent (M3, kaynaklı)** | 0,614 | 0,896 | 0,729 | [0,627; 0,814] | 0,787 | 0,849 | 0,416 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: B1 LLM öz-değerlendirme (kanıtsız). Colab koşuları bitince tablo kendiliğinden tamamlanır.

## Deney 1: RAGTruth tam test (600)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,459 | 0,883 | 0,604 | [0,555; 0,652] | 0,605 | 0,675 | 0,162 |
| NLI doğrulayıcı (DeBERTa) | 0,461 | 0,844 | 0,597 | [0,549; 0,647] | 0,610 | 0,705 | 0,178 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: B1 LLM öz-değerlendirme (kanıtsız). Colab koşuları bitince tablo kendiliğinden tamamlanır.
