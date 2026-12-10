"""Aşama 1: RAGTruth ve HaluEval-QA istatistikleri. Kullanım: python scripts/ragtruth_halueval_stats.py data/raw"""
import json, sys, collections, statistics as st
d = sys.argv[1]
src = {}
for l in open(f"{d}/ragtruth/dataset/source_info.jsonl"):
    r = json.loads(l); src[r["source_id"]] = r
resp = [json.loads(l) for l in open(f"{d}/ragtruth/dataset/response.jsonl")]
C = collections.Counter
print("splits", C(r["split"] for r in resp))
print("quality", C(r["quality"] for r in resp))
tbl = collections.defaultdict(lambda: [0,0])
for r in resp:
    k=(src[r["source_id"]]["task_type"], r["split"]); tbl[k][0]+=1; tbl[k][1]+= bool(r["labels"])
for k,v in sorted(tbl.items()): print(k, v, f"{100*v[1]/v[0]:.1f}%")
m = collections.defaultdict(lambda:[0,0])
for r in resp:
    m[r["model"]][0]+=1; m[r["model"]][1]+=bool(r["labels"])
for k,v in sorted(m.items(), key=lambda x:x[1][1]/x[1][0]): print(k, v, f"{100*v[1]/v[0]:.1f}%")
lt = C(); 
for r in resp:
    for s in r["labels"]: lt[s.get("label_type")]+=1
print("label types", lt)
print("label keys", resp[next(i for i,r in enumerate(resp) if r["labels"])]["labels"][0].keys())
ex = next(r for r in resp if r["labels"] and src[r["source_id"]]["task_type"]=="QA")
print("QA source_info sample:", json.dumps(src[ex["source_id"]]["source_info"])[:600])
print("EX response:", ex["response"][:500]); print("EX labels:", ex["labels"])
print("resp words median", st.median(len(r["response"].split()) for r in resp))
qa = [json.loads(l) for l in open(f"{d}/halueval/qa_data.json")]
print("halueval n", len(qa), "knowledge words median", st.median(len(q["knowledge"].split()) for q in qa), "right ans words median", st.median(len(q["right_answer"].split()) for q in qa), "hall words median", st.median(len(q["hallucinated_answer"].split()) for q in qa))
