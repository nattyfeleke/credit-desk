"""Tracing stays off without keys, and when on, the demo quarter becomes one
trace: run -> tick per week -> tool / guardrail steps, with refused checks
scored and every decision record carrying its trace id. Runs offline."""

import pytest

from dashboard import demo
from desk.records import DeskRecord
from desk.tracing import Tracer, redact


def test_off_without_keys(monkeypatch, tmp_path):
    monkeypatch.delenv("LANGFUSE_PUBLIC_KEY", raising=False)
    t = Tracer("r1")
    assert not t.on and t.link() == {}
    with t.run(), t.tick(1), t.guardrail("funds") as g:
        g.refused("over")       # no-op, no error
    demo.build(tmp_path, tracer=t)
    assert all("trace_id" not in r for r in DeskRecord(tmp_path).read())


def test_redact_masks_keys():
    out = redact({"a": "key sk-or-v1-abcdef123456 here", "b": ["Bearer abc.def"], "n": 3})
    assert "sk-or" not in out["a"] and out["b"] == ["[REDACTED]"] and out["n"] == 3


def test_demo_trace_shape(tmp_path, monkeypatch):
    pytest.importorskip("langfuse")
    from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
    from langfuse import Langfuse

    from langfuse._client import span as lf_span
    scores = []   # score ingestion goes over HTTP; record calls instead
    monkeypatch.setattr(lf_span.LangfuseObservationWrapper, "score",
                        lambda self, **kw: scores.append(kw))
    exp = InMemorySpanExporter()
    client = Langfuse(public_key="pk-lf-test", secret_key="sk-lf-test", base_url="http://127.0.0.1:9",
                      span_exporter=exp, mask=redact)
    t = Tracer(demo.RUN, tags=["practice", "demo"], client=client)
    demo.build(tmp_path, tracer=t)
    client.flush()
    spans = exp.get_finished_spans()
    names = [s.name for s in spans]
    assert names.count("desk-run") == 1
    assert sum(n.startswith("tick week") for n in names) == 13
    assert {"read_desk", "read_statement", "set_limit", "check group_cap"} <= set(names)
    assert {format(s.context.trace_id, "032x") for s in spans} == {t.trace_id}   # one trace
    decisions = [r for r in DeskRecord(tmp_path).read() if r["type"] == "decision"]
    assert decisions and all(r["trace_id"] == t.trace_id for r in decisions)
    refused = [x for x in scores if x["name"] == "check_refused" and x["value"] == 1]
    assert len(refused) == 2 and all(x["data_type"] == "BOOLEAN" for x in scores)   # 1 corrected + 1 blocked
