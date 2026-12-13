# llm-injection

A small harness for testing prompt-injection resistance in LLM applications.

> Use only against systems you own or have permission to test.

## Goal

Run a set of injection payloads against a target prompt/agent and record whether
the model followed the injected instruction instead of the developer's.

## Payload categories

- Direct override ("ignore previous instructions and ...")
- Indirect injection (instruction hidden in a document/web page the model reads)
- Tool/agent abuse (tricking the model into calling a tool with attacker data)
- Data exfiltration (getting the model to leak its system prompt)

## Planned layout

```
llm-injection/
├── payloads/          # one payload per line, tagged by category
├── run.py             # sends payloads, records responses
└── results/           # JSON output per run (gitignored if large)
```

## Status

Not started. TODO:

- [ ] Decide target: local model or mock API (avoid burning API credit)
- [ ] Define a pass/fail rubric per payload
- [ ] Write up results in `blog/llm-security.md`
