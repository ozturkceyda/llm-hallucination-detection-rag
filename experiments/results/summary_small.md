| method | threshold_from | precision | recall | f1 | f1_ci | auroc | auroc_ci | auprc | ece | span_f1 |
|---|---|---|---|---|---|---|---|---|---|---|
| b0_lexical | dev | 0.420 | 0.875 | 0.568 | [0.465, 0.654] | 0.594 | [0.503, 0.682] | 0.355 | 0.421 | 0.116 |
| b1_self_eval | dev | 0.375 | 0.938 | 0.536 | [0.444, 0.617] | 0.616 | [0.552, 0.675] | 0.382 | 0.481 | - |
| b2_selfcheck | dev | 0.341 | 0.958 | 0.503 | [0.409, 0.585] | 0.574 | [0.472, 0.678] | 0.398 | 0.252 | 0.090 |
| m1_nli | dev | 0.385 | 0.875 | 0.535 | [0.429, 0.616] | 0.683 | [0.585, 0.773] | 0.499 | 0.428 | 0.122 |
| m3_verifier | 0.5 (dev yok) | 0.614 | 0.896 | 0.729 | [0.627, 0.814] | 0.849 | [0.781, 0.907] | 0.641 | 0.171 | 0.416 |

Test: 150 cevap, halüsinasyon oranı %32.0. Referans: her şeye 'halüsinasyon' diyen yöntemin F1'i 0.485; AUPRC'nin rastgele değeri 0.320.

McNemar (aynı örneklerde doğru/yanlış farkı):

- b0_lexical vs b1_self_eval: yalnız b0_lexical doğru 32, yalnız b1_self_eval doğru 18, p = 0.0649
- b0_lexical vs b2_selfcheck: yalnız b0_lexical doğru 36, yalnız b2_selfcheck doğru 9, p = 0.0001
- b0_lexical vs m1_nli: yalnız b0_lexical doğru 21, yalnız m1_nli doğru 12, p = 0.1628
- b0_lexical vs m3_verifier: yalnız b0_lexical doğru 18, yalnız m3_verifier doğru 50, p = 0.0001
- b1_self_eval vs b2_selfcheck: yalnız b1_self_eval doğru 23, yalnız b2_selfcheck doğru 10, p = 0.0351
- b1_self_eval vs m1_nli: yalnız b1_self_eval doğru 22, yalnız m1_nli doğru 27, p = 0.5682
- b1_self_eval vs m3_verifier: yalnız b1_self_eval doğru 7, yalnız m3_verifier doğru 53, p = 0.0000
- b2_selfcheck vs m1_nli: yalnız b2_selfcheck doğru 10, yalnız m1_nli doğru 28, p = 0.0051
- b2_selfcheck vs m3_verifier: yalnız b2_selfcheck doğru 7, yalnız m3_verifier doğru 66, p = 0.0000
- m1_nli vs m3_verifier: yalnız m1_nli doğru 11, yalnız m3_verifier doğru 52, p = 0.0000
