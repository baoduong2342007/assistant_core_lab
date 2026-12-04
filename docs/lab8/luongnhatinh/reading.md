# Lab 08 H2 Reading Reflection (Draft) — `luongnhatinh`

> **Status:** Draft prepared from [OWASP LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html) — requires Minh's personal reading and confirmation before LMS submission.

Prompt injection (OWASP LLM01) is the risk that untrusted user or retrieved text overrides system instructions—for example tricking our assistant into revealing a system prompt or reporting a fabricated fee—so we defend against it by running deterministic input guardrails (`looks_like_injection`) before routing or LLM calls and keeping fee math in validated deterministic Python functions rather than trusting model text. With `pytest` regression tests covering each observed failure mode, any future change to the router, guardrails, or retrieval layer immediately fails CI if that vulnerability returns.
