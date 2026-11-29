#!/usr/bin/env python3
"""PreToolUse hook that keeps a chart visible in the Claude desktop app.

The desktop app folds back-to-back tool calls into one collapsed row, and a
chart call folded in there is never seen. A chart shows open when text comes
right before the call and right after it. This hook:

- adds a reminder to the model's context on every chart call (the model
  reads it next to the tool result, which is where "text after" matters);
- denies a chart call whose preceding block in the same assistant message is
  a tool call, or that opens its message (so the block before it is the
  previous step's tool call or the prompt), with a reason telling the model
  to write a line of text first.

It reads the preceding block from the transcript. The transcript is written
asynchronously and lags the hook by about a second and a half, so the hook
polls until the line holding this call's tool_use_id appears. When the line
never shows up, the read tail ends before the answer, or anything else goes
wrong, it lets the call through with the reminder alone: a stuck hook must not stop charts altogether.

Wire it in ~/.claude/settings.json with a PreToolUse matcher naming the chart
tools; see the README.
"""

import json
import os
import sys
import time

WAIT_SECONDS = float(os.environ.get("CHART_HOOK_WAIT", "5"))
POLL_SECONDS = 0.1
TAIL_BYTES = int(os.environ.get("CHART_HOOK_TAIL_BYTES", 8 * 1024 * 1024))

REMINDER = (
    "Chart visibility in the desktop app: the app folds a chart call into the "
    "collapsed tool-call group whenever another tool call sits right before "
    "or right after it, and the user never sees a folded chart. A chart shows "
    "open when a line of text comes right before the call and text comes right "
    "after it, before any next tool call. A failed chart call and its retry "
    "fold together, so the data is checked before the call."
)

DENY_REASON = (
    "Not run, so the chart stays visible: the block right before this chart "
    "call is {what}, not text, and the desktop app folds a chart that sits "
    "next to another tool call into the collapsed group, where the user never "
    "sees it. Write a line of text for the user first, then call the chart "
    "again in its own message, and write text right after it before any other "
    "tool call."
)

THINKING = ("thinking", "redacted_thinking")
UNKNOWN = {"type": "unknown"}


def emit(decision=None, reason=None):
    out = {"hookEventName": "PreToolUse", "additionalContext": REMINDER}
    if decision:
        out["permissionDecision"] = decision
        out["permissionDecisionReason"] = reason
    print(json.dumps({"hookSpecificOutput": out}))


def read_tail(path):
    with open(path, "rb") as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        start = max(0, size - TAIL_BYTES)
        f.seek(start)
        data = f.read()
    lines = data.decode("utf-8", errors="replace").splitlines()
    if start > 0 and lines:
        lines = lines[1:]  # the first line is cut mid-way
    return lines, start > 0


def blocks(entry):
    content = (entry.get("message") or {}).get("content")
    return content if isinstance(content, list) else []


def find_call(lines, tool_use_id):
    """Index of the assistant line holding this tool_use, and its message id."""
    for i in range(len(lines) - 1, -1, -1):
        line = lines[i]
        if tool_use_id not in line:
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if entry.get("type") != "assistant":
            continue
        for b in blocks(entry):
            if b.get("type") == "tool_use" and b.get("id") == tool_use_id:
                return i, (entry.get("message") or {}).get("id")
    return None, None


def preceding_block(lines, index, message_id, tool_use_id, truncated):
    """The block right before this call in its own assistant message.

    Each block of a message is its own transcript line, sharing the message
    id; the results of parallel calls can land between them, so lines of
    other types, and the meta lines that follow some results, are skipped.
    Thinking blocks are skipped too: the app shows them apart from the
    tool-call group. Returns None when the call opens its message, and
    UNKNOWN when the read tail ends before that is settled.
    """
    entry = json.loads(lines[index])
    earlier = []
    for b in blocks(entry):
        if b.get("type") == "tool_use" and b.get("id") == tool_use_id:
            break
        earlier.append(b)
    for b in reversed(earlier):
        if b.get("type") not in THINKING:
            return b
    for i in range(index - 1, -1, -1):
        try:
            entry = json.loads(lines[i])
        except ValueError:
            continue
        kind = entry.get("type")
        if kind == "user":
            if entry.get("isMeta"):
                continue  # an image note or a skill's text after a result
            results = blocks(entry)
            if not results or any(
                b.get("type") != "tool_result" for b in results
            ):
                return None  # reached the prompt
            continue
        if kind != "assistant":
            continue
        if (entry.get("message") or {}).get("id") != message_id:
            return None  # reached the previous message
        for b in reversed(blocks(entry)):
            if b.get("type") not in THINKING:
                return b
    return UNKNOWN if truncated else None


def decide(payload):
    if payload.get("agent_id"):
        return "skip"  # a subagent's chart never reaches the user's view
    tool_use_id = payload.get("tool_use_id")
    path = payload.get("transcript_path")
    if not tool_use_id or not path or not os.path.exists(path):
        return "open"
    deadline = time.monotonic() + WAIT_SECONDS
    while True:
        lines, truncated = read_tail(path)
        index, message_id = find_call(lines, tool_use_id)
        if index is not None:
            break
        if time.monotonic() >= deadline:
            return "open"
        time.sleep(POLL_SECONDS)
    block = preceding_block(lines, index, message_id, tool_use_id, truncated)
    if block is UNKNOWN:
        return "open"
    if block is None:
        return "no-text"
    if block.get("type") == "text" and block.get("text", "").strip():
        return "text"
    if block.get("type") in ("tool_use", "server_tool_use"):
        return "tool"
    return "not-text"


def main():
    try:
        payload = json.load(sys.stdin)
        verdict = decide(payload)
    except Exception as exc:  # fail open: never stop a chart over a bug here
        print("chart-visible hook: %s" % exc, file=sys.stderr)
        verdict = "open"
    if verdict == "skip":
        return
    if verdict == "tool":
        emit("deny", DENY_REASON.format(what="another tool call"))
    elif verdict == "no-text":
        emit("deny", DENY_REASON.format(
            what="the previous step's tool call or the prompt"))
    elif verdict == "not-text":
        emit("deny", DENY_REASON.format(what="something other than text"))
    else:
        emit()


if __name__ == "__main__":
    main()
