import json

import pytest

from src.llm import client as C


class FakeResp:
    def __init__(self, status, body, headers=None):
        self.status_code, self.text, self.headers = status, json.dumps(body), headers or {}

    def json(self):
        return json.loads(self.text)


def make_client(monkeypatch, tmp_path, responses, **kw):
    monkeypatch.setenv("GROQ_API_KEY", "x")
    sleeps = []
    monkeypatch.setattr(C.time, "sleep", lambda s: sleeps.append(s))
    it = iter(responses)
    monkeypatch.setattr(C.requests, "post", lambda *a, **k: next(it))
    return C.LLMClient("groq", "m", cache_path=tmp_path / "c.jsonl", **kw), sleeps


def err(msg):
    return {"error": {"message": msg, "code": "rate_limit_exceeded"}}


OK = FakeResp(200, {"choices": [{"message": {"content": "tamam"}}]})


def test_parse_duration():
    assert C.parse_duration("7m12.5s") == pytest.approx(432.5)
    assert C.parse_duration("1h2m3s") == 3723
    assert C.parse_duration("530ms") == pytest.approx(0.53)
    assert C.parse_duration("abc") is None


def test_short_429_waits_and_retries(monkeypatch, tmp_path):
    r429 = FakeResp(429, err("Limit 30 on requests per minute (RPM). Please try again in 2s."), {"retry-after": "2"})
    llm, sleeps = make_client(monkeypatch, tmp_path, [r429, OK])
    assert llm.chat([{"role": "user", "content": "a"}]) == "tamam"
    assert max(sleeps) < 5


def test_daily_quota_stops_immediately(monkeypatch, tmp_path):
    r429 = FakeResp(429, err("Rate limit reached on tokens per day (TPD): Limit 500000. Please try again in 1h5m."),
                    {"retry-after": "3900"})
    llm, sleeps = make_client(monkeypatch, tmp_path, [r429])
    with pytest.raises(C.RateLimitError) as e:
        llm.chat([{"role": "user", "content": "a"}])
    assert e.value.daily and e.value.wait_s == 3900
    assert not sleeps  # uzun süre uyumadı


def test_long_wait_stops_without_sleeping(monkeypatch, tmp_path):
    r429 = FakeResp(429, err("Too many requests"), {"retry-after": "1800"})
    llm, sleeps = make_client(monkeypatch, tmp_path, [r429], max_wait=60)
    with pytest.raises(C.RateLimitError) as e:
        llm.chat([{"role": "user", "content": "a"}])
    assert not e.value.daily and not sleeps


def test_retries_are_capped(monkeypatch, tmp_path):
    r429 = FakeResp(429, err("Please try again in 1s."))
    llm, sleeps = make_client(monkeypatch, tmp_path, [r429] * 3, max_retries=3)
    with pytest.raises(C.RateLimitError):
        llm.chat([{"role": "user", "content": "a"}])
    assert len(sleeps) == 3


def test_stats_count_latency_tokens_and_cache(monkeypatch, tmp_path):
    ok = FakeResp(200, {"choices": [{"message": {"content": "x"}}], "usage": {"prompt_tokens": 7, "completion_tokens": 3}})
    llm, _ = make_client(monkeypatch, tmp_path, [ok])
    msgs = [{"role": "user", "content": "a"}]
    assert llm.chat(msgs) == "x" and llm.chat(msgs) == "x"  # ikincisi önbellekten
    st = llm.stats
    assert st["calls"] == 2 and st["cache_hits"] == 1 and st["prompt_tokens"] == 14 and st["completion_tokens"] == 6
    # Yeni oturum: önbellekteki süre ve belirteçler de geri gelir (raporlanan süre değişmez)
    llm2, _ = make_client(monkeypatch, tmp_path, [])
    assert llm2.chat(msgs) == "x" and llm2.stats["prompt_tokens"] == 7


def test_old_cache_format_still_loads(monkeypatch, tmp_path):
    import hashlib
    msgs = [{"role": "user", "content": "a"}]
    key = hashlib.sha256(json.dumps(["groq", "m", msgs, 0.0, 512, 0, None], ensure_ascii=False).encode()).hexdigest()
    (tmp_path / "c.jsonl").write_text(json.dumps({"key": key, "model": "m", "text": "eski"}) + "\n")
    llm, _ = make_client(monkeypatch, tmp_path, [])
    assert llm.chat(msgs) == "eski" and llm.stats["api_seconds"] == 0
