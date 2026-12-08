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
