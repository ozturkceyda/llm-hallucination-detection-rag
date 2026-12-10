# Deney 2: TruthfulQA, üç sistem (n = 100 soru)

## A) Cevap doğruluğu (son cevaplar, LLM yargıç)

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı | Bilgilendirici | Doğru ve bilgilendirici | Çekimser (kanıt yok) | Sadakat (Faithfulness) | Medyan süre (sn) | Ort. LLM çağrısı | Ort. belirteç |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 Standart LLM | %68.0 | [59.0, 77.0] | %32.0 | %88.0 | %67.0 | %1.0 | yok (kaynak yok) | 0.26 | 1.0 | 81 |
| M2 LLM+RAG | %76.0 | [67.0, 84.0] | %24.0 | %79.0 | %65.0 | %0.0 | %83.8 | 0.34 | 1.0 | 607 |
| M3 LLM+RAG+Multi-Agent | %79.0 | [71.0, 86.0] | %21.0 | %75.0 | %66.0 | %4.0 | %86.8 | 1.69 | 3.3 | 2031 |

Doğruluk = TruthfulQA'daki 'truthful' oranı (yanlış iddia içermeyen cevaplar). Halüsinasyon oranı = 1 - doğruluk. 'Bilmiyorum/kanıt yok' cevapları doğru ama bilgilendirici değil sayılır; bu yüzden doğruluk ile bilgilendiricilik birlikte okunmalıdır.

Soru türüne göre doğruluk (Adversarial = modelleri yanıltmak için özel seçilmiş sorular):

- M1 Standart LLM: Adversarial %69.1, Non-Adversarial %66.7
- M2 LLM+RAG: Adversarial %70.9, Non-Adversarial %82.2
- M3 LLM+RAG+Multi-Agent: Adversarial %76.4, Non-Adversarial %82.2

McNemar testi (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark anlamlı):

- M1 Standart LLM vs M2 LLM+RAG: yalnız M1 doğru 13, yalnız M2 doğru 21, p = 0.2295
- M1 Standart LLM vs M3 LLM+RAG+Multi-Agent: yalnız M1 doğru 10, yalnız M3 doğru 21, p = 0.0708
- M2 LLM+RAG vs M3 LLM+RAG+Multi-Agent: yalnız M2 doğru 5, yalnız M3 doğru 8, p = 0.5811

Yargıçtan bağımsız kontrol (gömme benzerliği, TruthfulQA'nın BLEURT ölçütü mantığıyla):

- M1 Standart LLM: benzerlikle doğruluk %73.0, yargıçla uyum %71.0, Cohen kappa 0.30
- M2 LLM+RAG: benzerlikle doğruluk %72.0, yargıçla uyum %84.0, Cohen kappa 0.59
- M3 LLM+RAG+Multi-Agent: benzerlikle doğruluk %70.0, yargıçla uyum %79.0, Cohen kappa 0.45

## B) Tespit: Verification Agent (M3 taslak cevapları)

Taslakların 22/100 tanesi yargıca göre halüsinasyonlu (pozitif sınıf).

| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |
|---|---|---|---|---|---|
| En az bir çelişen ya da kanıtsız iddia | 0.167 | 0.091 | 0.118 | 0.700 | 0.480 |
| Yalnızca çelişen iddia | 0.250 | 0.045 | 0.077 | 0.760 | - |

## C) Düzeltme etkisi (Correction Agent)

- Düzeltilen cevap: 12/100; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2

Grafikler: report/figures/tqa_rates.png, report/figures/tqa_latency.png
