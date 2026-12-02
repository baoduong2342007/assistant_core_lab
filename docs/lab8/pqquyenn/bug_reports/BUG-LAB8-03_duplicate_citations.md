# BUG-LAB8-03: RagAnswerer preserves duplicate source citations from LLM draft

**Found by:** `pqquyenn`   **Date:** 2026-12-02   **Severity:** minor
**Where:** retrieval / AI (`src/assistant_core/rag/answerer.py`)

## Steps to reproduce
1. Run `RagAnswerer(index, llm).answer("I lost my student card")` where `llm` returns valid JSON with `"source_ids": ["S26#3", "S26#3"]`.

## Expected
`response.sources` contains each cited source only once (`["S26#3"]`).

## Actual (paste the exact output or error)
```text
FAILED tests/test_my_regressions.py::test_rag_deduplicates_citations_and_preserves_fallback_and_oos_abstain
AssertionError: assert ['S26#3', 'S26#3'] == ['S26#3']
```

## Evidence
- `tests/test_my_regressions.py::test_rag_deduplicates_citations_and_preserves_fallback_and_oos_abstain`

## Cause (after investigation)
`RagAnswerer.answer()` built `sources=[sources[i] for i in draft.source_ids]` directly without deduplicating repeated IDs in `draft.source_ids`.

## Fix (commit / PR link) and regression test name
- Deduplicated `draft.source_ids` preserving order with `dict.fromkeys(draft.source_ids)` in `src/assistant_core/rag/answerer.py`.
- Regression test: `tests/test_my_regressions.py::test_rag_deduplicates_citations_and_preserves_fallback_and_oos_abstain`
