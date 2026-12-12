| method | threshold_from | precision | recall | f1 | f1_ci | auroc | auroc_ci | auprc | ece | span_f1 |
|---|---|---|---|---|---|---|---|---|---|---|
| b0_lexical | dev | 0.459 | 0.883 | 0.604 | [0.555, 0.652] | 0.675 | [0.631, 0.715] | 0.443 | 0.376 | 0.162 |
| b1_self_eval | dev | 0.394 | 0.932 | 0.554 | [0.510, 0.600] | 0.589 | [0.560, 0.620] | 0.388 | 0.465 | - |
| m1_nli | dev | 0.461 | 0.844 | 0.597 | [0.549, 0.647] | 0.705 | [0.663, 0.746] | 0.510 | 0.395 | 0.178 |

Test: 600 cevap, halüsinasyon oranı %34.2. Referans: her şeye 'halüsinasyon' diyen yöntemin F1'i 0.509; AUPRC'nin rastgele değeri 0.342.

McNemar (aynı örneklerde doğru/yanlış farkı):

- b0_lexical vs b1_self_eval: yalnız b0_lexical doğru 143, yalnız b1_self_eval doğru 72, p = 0.0000
- b0_lexical vs m1_nli: yalnız b0_lexical doğru 75, yalnız m1_nli doğru 78, p = 0.8716
- b1_self_eval vs m1_nli: yalnız b1_self_eval doğru 68, yalnız m1_nli doğru 142, p = 0.0000
