"""Aşama 1: HaluEval-QA uzunluk yanlılığı testi. Kullanım: python scripts/halueval_length_baseline.py data/raw/halueval/qa_data.json"""
import json, sys, random
qa=[json.loads(l) for l in open(sys.argv[1])]
# each item -> 2 samples; predict hallucinated if words > threshold
X=[(len(q["right_answer"].split()),0) for q in qa]+[(len(q["hallucinated_answer"].split()),1) for q in qa]
best=max(((sum((w>t)==y for w,y in X)/len(X)),t) for t in range(1,15))
print("length-only accuracy %.3f at threshold >%d words"%best)
# pairwise: longer one is hallucinated
print("pairwise longer=hall: %.3f"%(sum(len(q["hallucinated_answer"].split())>len(q["right_answer"].split()) for q in qa)/len(qa)))
