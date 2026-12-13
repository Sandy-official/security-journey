# What I learned about LLM prompt injection

> Status: draft — replace this outline with the full post.

## Hook

A chatbot that can read your email is also a chatbot that can be told what to do
by whoever wrote that email.

## Background

- Prompt injection: untrusted text is treated as instructions by the model.
- Direct vs indirect injection.

## What I tested

- TODO: link `../projects/llm-injection/`
- Payload categories and pass/fail rubric.

## Results

- TODO: table of payloads, model, and whether it complied.

## Defensive takeaways

- Treat model output and tool arguments as untrusted.
- Separate "data" from "instructions"; never let tool results change the goal.
- Least privilege on tools; human approval for destructive actions.

## Links

- Project: `../projects/llm-injection/`
- Detection/writeup: `../writeups/`
