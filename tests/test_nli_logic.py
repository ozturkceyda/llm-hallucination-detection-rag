"""NLI modelini indirmeden, sahte bir puanlayıcıyla birleştirme mantığını test eder."""
from src.baselines.selfcheck import selfcheck_nli
from src.verification.nli import NLIResult, score_response


class FakeNLI:
    """Hipotezin tüm sözcükleri öncülde geçiyorsa 'destekler', yoksa 'çelişir' der."""

    def score_pairs(self, premises, hypotheses):
        out = []
        for p, h in zip(premises, hypotheses):
            ok = all(w.strip(".").lower() in p.lower() for w in h.split())
            out.append(NLIResult(entail=0.9 if ok else 0.05, contradict=0.05 if ok else 0.9))
        return out


def test_score_response_flags_unsupported_sentence():
    r = score_response(FakeNLI(), "The cafe opens at nine. It serves tea.", "The cafe opens at nine. It serves pizza.")
    s = [x["score"] for x in r["sentences"]]
    assert s[0] < 0.2 and s[1] > 0.9 and r["score"] == max(s)


def test_selfcheck_consistent_vs_inconsistent():
    samples = ["Paris is the capital of France.", "The capital of France is Paris."]
    r = selfcheck_nli(FakeNLI(), "Paris is the capital. Berlin hosts it.", samples)
    assert r["sentences"][0]["score"] < 0.1 and r["sentences"][1]["score"] > 0.9
