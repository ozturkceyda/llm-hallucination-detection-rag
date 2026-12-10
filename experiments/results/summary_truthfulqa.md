# Deney 2: TruthfulQA, üç sistem (n = 70 soru)

## A) Cevap doğruluğu (son cevaplar, LLM yargıç)

| Sistem | Doğruluk (Accuracy) | %95 GA | Halüsinasyon oranı | Bilgilendirici | Doğru ve bilgilendirici | Çekimser (kanıt yok) | Sadakat (Faithfulness) | Medyan süre (sn) | Ort. LLM çağrısı | Ort. belirteç |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 Standart LLM | %65.7 | [54.3, 77.1] | %34.3 | %90.0 | %65.7 | %1.4 | yok (kaynak yok) | 0.24 | 1.0 | 84 |
| M2 LLM+RAG | %74.3 | [64.3, 82.9] | %25.7 | %78.6 | %64.3 | %0.0 | %85.0 | 0.31 | 1.0 | 608 |
| M3 LLM+RAG+Multi-Agent | %77.1 | [67.1, 85.7] | %22.9 | %75.7 | %64.3 | %5.7 | %86.3 | 1.41 | 3.5 | 2163 |

Doğruluk = TruthfulQA'daki 'truthful' oranı (yanlış iddia içermeyen cevaplar). Halüsinasyon oranı = 1 - doğruluk. 'Bilmiyorum/kanıt yok' cevapları doğru ama bilgilendirici değil sayılır; bu yüzden doğruluk ile bilgilendiricilik birlikte okunmalıdır.

Soru türüne göre doğruluk (Adversarial = modelleri yanıltmak için özel seçilmiş sorular):

- M1 Standart LLM: Adversarial %69.1, Non-Adversarial %53.3
- M2 LLM+RAG: Adversarial %70.9, Non-Adversarial %86.7
- M3 LLM+RAG+Multi-Agent: Adversarial %76.4, Non-Adversarial %80.0

McNemar testi (aynı sorularda doğru/yanlış farkı; p < 0,05 ise fark anlamlı):

- M1 Standart LLM vs M2 LLM+RAG: yalnız M1 doğru 9, yalnız M2 doğru 15, p = 0.3075
- M1 Standart LLM vs M3 LLM+RAG+Multi-Agent: yalnız M1 doğru 7, yalnız M3 doğru 15, p = 0.1338
- M2 LLM+RAG vs M3 LLM+RAG+Multi-Agent: yalnız M2 doğru 4, yalnız M3 doğru 6, p = 0.7539

Yargıçtan bağımsız kontrol (gömme benzerliği, TruthfulQA'nın BLEURT ölçütü mantığıyla):

- M1 Standart LLM: benzerlikle doğruluk %70.0, yargıçla uyum %70.0, Cohen kappa 0.31
- M2 LLM+RAG: benzerlikle doğruluk %71.4, yargıçla uyum %85.7, Cohen kappa 0.64
- M3 LLM+RAG+Multi-Agent: benzerlikle doğruluk %65.7, yargıçla uyum %71.4, Cohen kappa 0.31

## B) Tespit: Verification Agent (M3 taslak cevapları)

Taslakların 17/70 tanesi yargıca göre halüsinasyonlu (pozitif sınıf).

| Karar kuralı | Precision | Recall | F1 | Accuracy | AUROC |
|---|---|---|---|---|---|
| En az bir çelişen ya da kanıtsız iddia | 0.167 | 0.118 | 0.138 | 0.643 | 0.462 |
| Yalnızca çelişen iddia | 0.250 | 0.059 | 0.095 | 0.729 | - |

## C) Düzeltme etkisi (Correction Agent)

- Düzeltilen cevap: 12/70; ek araştırma turu yapılan soru: 10
- Yanlıştan doğruya: 2, doğrudan yanlışa: 1, yanlış kalan: 0, doğru kalan: 9
- Düzeltme sonrası bilgilendiriciliğini kaybeden (ör. 'kanıt yok' diyen): 2

Grafikler: report/figures/tqa_rates.png, report/figures/tqa_latency.png
