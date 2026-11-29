#!/usr/bin/env python3
"""Tests for chart-visible.py: synthetic transcripts in the shape Claude Code
writes (one line per content block, blocks of one message sharing its id),
plus, when given paths, real transcripts cut at each chart call.

Run: python3 hooks/tests/test_chart_visible.py [transcript.jsonl ...]
"""
import json, os, subprocess, sys, tempfile, threading, time

HOOK = os.path.join(os.path.dirname(__file__), "..", "chart-visible.py")
CHART = "mcp__easel__chart"


def run(lines, tool_use_id, extra=None, env=None, late=None):
    writer = None
    fd, path = tempfile.mkstemp(suffix=".jsonl")
    with os.fdopen(fd, "w") as f:
        f.write("".join(json.dumps(l) + "\n" for l in lines))
    if late:  # lines the writer flushes after the hook has started
        def append():
            time.sleep(late[0])
            with open(path, "a") as f:
                f.write("".join(json.dumps(l) + "\n" for l in late[1]))
        writer = threading.Thread(target=append)
        writer.start()
    payload = {"hook_event_name": "PreToolUse", "tool_name": CHART,
               "tool_use_id": tool_use_id, "transcript_path": path,
               "tool_input": {}}
    payload.update(extra or {})
    t0 = time.monotonic()
    p = subprocess.run([sys.executable, HOOK], input=json.dumps(payload),
                       capture_output=True, text=True,
                       env=dict(os.environ, **(env or {})))
    took = time.monotonic() - t0
    if writer:
        writer.join()
    os.unlink(path)
    out = json.loads(p.stdout) if p.stdout.strip() else None
    return out, took, p


def verdict(out):
    if out is None:
        return "silent"
    h = out["hookSpecificOutput"]
    assert h["hookEventName"] == "PreToolUse", h
    assert "Chart visibility" in h["additionalContext"], h
    if h.get("permissionDecision") == "deny":
        assert "Write a line of text" in h["permissionDecisionReason"], h
    return h.get("permissionDecision", "allow")


def prompt(text="hi"):
    return {"type": "user", "message": {"role": "user", "content": text}}

def asst(mid, block):
    return {"type": "assistant", "message": {"id": mid, "content": [block]}}

def text(t): return {"type": "text", "text": t}
def think(): return {"type": "thinking", "thinking": "..."}
def use(i, name=CHART): return {"type": "tool_use", "id": i, "name": name, "input": {}}
def result(i):
    return {"type": "user", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": i, "content": "ok"}]}}
def noise(): return {"type": "attachment"}
def meta(content):
    return {"type": "user", "isMeta": True, "message": {"role": "user", "content": content}}


CASES = [
    ("text right before", "allow",
     [prompt(), asst("m1", think()), asst("m1", text("Here it is:")),
      asst("m1", use("c1"))], "c1"),
    ("text, thinking, chart", "allow",
     [prompt(), asst("m1", text("Here:")), asst("m1", think()),
      asst("m1", use("c1"))], "c1"),
    ("chart opens a message after a Bash step", "deny",
     [prompt(), asst("m1", use("b1", "Bash")), result("b1"), noise(),
      asst("m2", think()), asst("m2", use("c1"))], "c1"),
    ("chart right after a parallel call, result between", "deny",
     [prompt(), asst("m1", text("Checking")), asst("m1", use("b1", "Bash")),
      result("b1"), asst("m1", use("c1"))], "c1"),
    ("retry after a failed chart", "deny",
     [prompt(), asst("m1", text("Chart:")), asst("m1", use("c0")),
      result("c0"), asst("m2", use("c1"))], "c1"),
    ("chart first thing in the turn", "deny",
     [prompt(), asst("m1", think()), asst("m1", use("c1"))], "c1"),
    ("whitespace-only text", "deny",
     [prompt(), asst("m1", text("  \n")), asst("m1", use("c1"))], "c1"),
    ("text, then a Read's result and its image note, then chart", "allow",
     [prompt(), asst("m1", use("r1", "Read")), asst("m1", text("Chart:")),
      result("r1"), meta("[Image: original 2560x1440]"),
      meta([{"type": "text", "text": "Base directory for this skill"}]),
      asst("m1", use("c1"))], "c1"),
    ("several blocks on one line", "allow",
     [prompt(), {"type": "assistant", "message": {"id": "m1", "content": [
         use("b1", "Bash"), text("Now the chart:"), use("c1")]}}], "c1"),
]


def main(real):
    fails = 0
    def check(name, want, got, note=""):
        nonlocal fails
        ok = want == got
        fails += not ok
        print("%s  %-48s want %-6s got %-6s %s" % ("ok  " if ok else "FAIL", name, want, got, note))

    for name, want, lines, tid in CASES:
        out, took, _ = run(lines, tid)
        check(name, want, verdict(out))

    # The transcript lags the hook: the call's lines arrive 1.5 s later.
    head = [prompt()]
    out, took, _ = run(head, "c1", late=(1.5, [asst("m1", text("Here:")), asst("m1", use("c1"))]))
    check("text and call flushed 1.5 s late", "allow", verdict(out), "%.2fs" % took)
    out, took, _ = run(head, "c1", late=(1.5, [asst("m1", use("b1", "Bash")), asst("m1", use("c1"))]))
    check("tool and call flushed 1.5 s late", "deny", verdict(out), "%.2fs" % took)
    out, took, _ = run(head, "c1", env={"CHART_HOOK_WAIT": "0.5"})
    check("call never flushed: fails open", "allow", verdict(out), "%.2fs" % took)
    out, took, _ = run(head, "c1", extra={"transcript_path": "/nonexistent.jsonl"})
    check("missing transcript: fails open", "allow", verdict(out))
    out, took, _ = run(head, "c1", extra={"agent_id": "a1"})
    check("inside a subagent: no opinion", "silent", verdict(out))
    # The read tail starts inside the message: unsettled, so it fails open.
    big = [asst("m1", text("x" * 5000)), asst("m1", use("b1", "Bash")),
           result("b1")] + [noise()] * 200 + [asst("m1", use("c1"))]
    out, took, _ = run(big, "c1", env={"CHART_HOOK_TAIL_BYTES": "3000"})
    check("tail ends before the answer: fails open", "allow", verdict(out))
    p = subprocess.run([sys.executable, HOOK], input="not json", capture_output=True, text=True)
    check("bad stdin: fails open", "allow", verdict(json.loads(p.stdout)))

    # Real transcripts, cut just after each chart call's line (what the hook
    # sees once the writer has flushed it). Printed for reading, not checked:
    # the right answer depends on what came before each call.
    for path in real:
        rows = [l for l in open(path) if l.strip()]
        for i, l in enumerate(rows):
            e = json.loads(l)
            for b in (e.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("mcp__easel__chart", "mcp__visualize__show_widget"):
                    out, took, _ = run([json.loads(r) for r in rows[:i + 1]], b["id"])
                    print("real  %s line %d: %s (%.2fs)" % (os.path.basename(path)[:8], i, verdict(out), took))
    print("failures: %d" % fails)
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
