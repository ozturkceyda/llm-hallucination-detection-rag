# Sonuç tabloları (otomatik üretildi: scripts/build_report.py)

## Deney 2: Ana sonuç tablosu

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 2: Bilgilendiricilik ve maliyet

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 2: Soru türüne göre

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 2: İstatistiksel testler

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 2: Verification Agent tespiti

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 2: Düzeltme etkisi

> ⏳ **Sonuçlar henüz yok.** Deneyler bitince `python scripts/build_report.py` bu bölümü otomatik doldurur (gerekli dosya: `experiments/results/summary_truthfulqa.csv`).

## Deney 1: RAGTruth küçük test (150)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,420 | 0,875 | 0,568 | [0,465; 0,654] | 0,573 | 0,594 | 0,116 |
| NLI doğrulayıcı (DeBERTa) | 0,385 | 0,875 | 0,535 | [0,429; 0,616] | 0,513 | 0,683 | 0,122 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: Verification Agent (M3, kaynaklı), B1 LLM öz-değerlendirme (kanıtsız), B2 SelfCheckGPT-NLI. Colab koşuları bitince tablo kendiliğinden tamamlanır.

## Deney 1: RAGTruth tam test (600)

| Yöntem | Precision | Recall | F1 | F1 %95 GA | Accuracy | AUROC | Span F1 |
|---|---|---|---|---|---|---|---|
| B0 Sözcük örtüşmesi | 0,459 | 0,883 | 0,604 | [0,555; 0,652] | 0,605 | 0,675 | 0,162 |
| NLI doğrulayıcı (DeBERTa) | 0,461 | 0,844 | 0,597 | [0,549; 0,647] | 0,610 | 0,705 | 0,178 |

*Pozitif sınıf = halüsinasyonlu cevap. Eşikler dev kümesinde seçildi (Verification Agent için sabit 0,5).*

> ⏳ Henüz sonucu olmayan yöntemler: B1 LLM öz-değerlendirme (kanıtsız). Colab koşuları bitince tablo kendiliğinden tamamlanır.
