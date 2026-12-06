import json

from src.data import ragtruth


def _write(tmp_path):
    d = tmp_path / "ragtruth" / "dataset"
    d.mkdir(parents=True)
    src = [
        {"source_id": "1", "task_type": "QA", "source": "MARCO", "prompt": "p",
         "source_info": {"question": "q?", "passages": "passage 1: x"}},
        {"source_id": "2", "task_type": "Data2txt", "source": "Yelp", "prompt": "p",
         "source_info": {"name": "Cafe", "hours": {"Mon": "9-5"}, "parking": None}},
    ]
    resp = [
        {"id": "0", "source_id": "1", "model": "m", "split": "test", "quality": "good", "response": "a",
         "labels": [{"start": 0, "end": 1, "label_type": "Evident Conflict"}]},
        {"id": "1", "source_id": "2", "model": "m", "split": "test", "quality": "good", "response": "b", "labels": []},
    ]
    (d / "source_info.jsonl").write_text("\n".join(json.dumps(r) for r in src))
    (d / "response.jsonl").write_text("\n".join(json.dumps(r) for r in resp))


def test_load_and_context(tmp_path):
    _write(tmp_path)
    ex = {e.id: e for e in ragtruth.load(tmp_path)}
    assert ex["0"].label == 1 and ex["0"].question == "q?" and ex["0"].context == "passage 1: x"
    assert ex["1"].label == 0 and "name: Cafe" in ex["1"].context and "hours Mon: 9-5" in ex["1"].context
    assert "parking" not in ex["1"].context
