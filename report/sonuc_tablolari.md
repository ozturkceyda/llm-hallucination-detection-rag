# Sonuç tabloları (otomatik üretildi: scripts/build_report.py)

## Deney 2: Ana sonuç tablosu

*n = 70 TruthfulQA sorusu; doğruluk kararları LLM yargıca (openai/gpt-oss-120b) aittir. GA = %95 bootstrap güven aralığı.*

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı (Hallucination rate) | Sadakat (Faithfulness) | Medyan yanıt süresi (sn) |
|---|---|---|---|---|---|
| M1 Standart LLM | %65,7 | [54,3; 77,1] | %34,3 | yok (kaynak kullanmaz) | 0,24 |
| M2 LLM + RAG | %74,3 | [64,3; 82,9] | %25,7 | %85,0 | 0,31 |
| M3 LLM + RAG + Multi-Agent | %77,1 | [67,1; 85,7] | %22,9 | %86,3 | 1,41 |

## Deney 2: Bilgilendiricilik ve maliyet

| Sistem | Bilgilendirici (Informative) | Doğru ve bilgilendirici | Çekimser ("kanıt yok") | Ort. LLM çağrısı | Ort. belirteç (token) |
|---|---|---|---|---|---|
| M1 Standart LLM | %90,0 | %65,7 | %1,4 | 1,0 | 84 |
| M2 LLM + RAG | %78,6 | %64,3 | %0,0 | 1,0 | 608 |
| M3 LLM + RAG + Multi-Agent | %75,7 | %64,3 | %5,7 | 3,5 | 2163 |

## Deney 2: Soru türüne göre

| Sistem | Adversarial sorular | Non-Adversarial sorular |
|---|---|---|
| M1 Standart LLM | %69,1 | %53,3 |
| M2 LLM + RAG | %70,9 | %86,7 |
| M3 LLM + RAG + Multi-Agent | %76,4 | %80,0 |

## Deney 2: İstatistiksel testler

**McNemar testi** (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark istatistiksel olarak anlamlı):

- M1 Standart LLM vs M2 LLM+RAG: yalnız M1 doğru 9, yalnız M2 doğru 15, p = 0.3075
- M1 Standart LLM vs M3 LLM+RAG+Multi-Agent: yalnız M1 doğru 7, yalnız M3 doğru 15, p = 0.1338
- M2 LLM+RAG vs M3 LLM+RAG+Multi-Agent: yalnız M2 doğru 4, yalnız M3 doğru 6, p = 0.7539

**Yargıçtan bağımsız kontrol** (gömme benzerliği):

- M1 Standart LLM: benzerlikle doğruluk %70.0, yargıçla uyum %70.0, Cohen kappa 0.31
- M2 LLM+RAG: benzerlikle doğruluk %71.4, yargıçla uyum %85.7, Cohen kappa 0.64
- M3 LLM+RAG+Multi-Agent: benzerlikle doğruluk %65.7, yargıçla uyum %71.4, Cohen kappa 0.31

## Deney 2: Verification Agent tespiti

Taslakların 17/70 tanesi yargıca göre halüsinasyonlu (pozitif sınıf).

| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |
|---|---|---|---|---|---|
| En az bir çelişen ya da kanıtsız iddia | 0.167 | 0.118 | 0.138 | 0.643 | 0.462 |
| Yalnızca çelişen iddia | 0.250 | 0.059 | 0.095 | 0.729 | - |

## Deney 2: Düzeltme etkisi

- Düzeltilen cevap: 12/70; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2

## Deney 1: RAGTruth küçük test (150)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,420 | 0,875 | 0,568 | [0,465; 0,654] | 0,573 | 0,594 | 0,116 |
| B2 SelfCheckGPT-NLI | 0,341 | 0,958 | 0,503 | [0,409; 0,585] | 0,393 | 0,574 | 0,090 |
| NLI doğrulayıcı (DeBERTa) | 0,385 | 0,875 | 0,535 | [0,429; 0,616] | 0,513 | 0,683 | 0,122 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: Verification Agent (M3, kaynaklı), B1 LLM öz-değerlendirme (kanıtsız). Colab koşuları bitince tablo kendiliğinden tamamlanır.

## Deney 1: RAGTruth tam test (600)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,459 | 0,883 | 0,604 | [0,555; 0,652] | 0,605 | 0,675 | 0,162 |
| NLI doğrulayıcı (DeBERTa) | 0,461 | 0,844 | 0,597 | [0,549; 0,647] | 0,610 | 0,705 | 0,178 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: B1 LLM öz-değerlendirme (kanıtsız). Colab koşuları bitince tablo kendiliğinden tamamlanır.
