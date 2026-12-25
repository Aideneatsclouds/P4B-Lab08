# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 8
- Student name: Yaaswiny Abbiramavally Thinaharan 
- Matric no: A24CS0213
- Group ID: <group work only, else n/a>
- AI level: 1
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

```markdown
# AI Use Log — Lab 08

## Entry 1

- Date: 2026-12-25 23:21 +08 (exact per-message timestamps not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- Purpose: explain
- Prompt: guide me though this
- Output: Explained NumPy axes (`axis=0` vs `axis=1`), `keepdims=True` broadcasting, vectorised expectations, non-square testing, and high-level guidance for T1–T5 and Q&A.
- Verified by: Cross-checked against the lab brief (`SECB3203_lab08_student.docx`) and upcoming `pytest` / `ruff` runs.
- My change: Accepted the conceptual overview and axis/broadcasting notes; kept the brief's AI-log requirement in mind.
- Used in: `AI_USE_LOG.md`, Q&A preparation, and general implementation planning.

---

## Entry 2

- Date: 2026-12-25 23:21 +08 (exact per-message timestamp not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- **Purpose: explain
- Prompt: `explain task 1`
- Output: Provided a vectorised `cpm(counts)` implementation using `np.asarray(..., dtype=float)`, `axis=0` column sums, zero-sum `ValueError` check, and scaling by `1_000_000`.
- Verified by: Ran `python -m pytest` (including `test_cpm_visible`) and `ruff check src`.
- My change: Accepted the implementation after confirming integer inputs stay float, original arrays are unmodified, and zero-total columns raise `ValueError`.
- Used in: `src/arrays.py` (`cpm`).

---

## Entry 3

- Date: 2026-12-25 23:21 +08 (exact per-message timestamp not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- Purpose: explain
- Prompt: `T2. log2p: log transform with a pseudocount (1 marks) log2p(x, pseudocount=1.0) returns log2(x + pseudocount) with the same shape as x. Raise ValueError for a negative value in x or a pseudocount that is not positive. What does that mean`
- Output: Provided a vectorised `log2p(x, pseudocount=1.0)` function validating `pseudocount <= 0` and negative entries in `x`, then returning `np.log2(arr + pseudocount)`.
- Verified by: Ran `python -m pytest` (including `test_log2p_visible`) and `ruff check src`.
- My change: Accepted the validation order and `np.log2` transform; verified shape preservation on array inputs.
- Used in: `src/arrays.py` (`log2p`).

---

## Entry 4

- Date: 2026-12-25 23:21 +08 (exact per-message timestamp not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- Purpose: explain
- Prompt: `Explain T3.`
- Output: Provided `zscore_rows(x)` using float conversion, `axis=1, keepdims=True` mean/std (`ddof=0`), and `np.divide(..., out=np.zeros_like(arr), where=std > 0)` to avoid `nan` and `RuntimeWarning`.
- Verified by: Ran `python -m pytest` (including `test_zscore_rows_visible` and custom tests) and `ruff check src`.
- My change: Accepted the `np.divide` mask approach and confirmed `arr` is float before `np.zeros_like(arr)` so decimal outputs are not truncated.
- Used in: `src/arrays.py` (`zscore_rows`).

---

## Entry 5

- Date: 2026-12-25 23:21 +08 (exact per-message timestamp not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- Purpose: explain
- Prompt: `T4. top_variable: rank the genes (2 marks) ... Hint: np.argsort(-variance) ... kind='stable'`
- Output: Provided `top_variable(x, n)` computing `arr.var(axis=1)`, sorting with `np.argsort(-variances, kind="stable")`, slicing `[:n]`, and gave a comparison snippet for raw counts vs. `log2p(cpm(counts))`.
- Verified by: Ran `python -m pytest` (including `test_top_variable_visible`), checked `counts_matrix.csv` ranking behavior, and ran `ruff check src`.
- My change: Accepted the stable descending sort and slice; noted the raw vs. `log2p(cpm(counts))` shift (especially `gene_C`) for Q&A notes.
- Used in: `src/arrays.py` (`top_variable`) and Q&A prep.

---

## Entry 6 

- Date: 2026-12-25 23:21 +08 (exact per-message timestamp not shown in chat)
- Tool: Gemini (exact model/version not shown in UI; accessed 2026-12-25, web interface)
- Purpose: debug
- Prompt: Follow-up prompts covering the `ModuleNotFoundError: No module named 'numpy'` / Python 3.15 `venv` issue, 8,000 staged files (`venv/`), and `T5. Your own tests, clean code and AI log (5 marks)`.
- Output: Diagnosed `venv`/Python 3.12 setup (`py install 3.12`), advised ignoring `venv/` in `.gitignore` instead of committing it, and provided three `zscore_rows` test cases (normal, non-square, zero-variance) plus `pytest`/`ruff` checklist.
- Verified by: Checked `git status`, ran `python -m pytest` on `tests/test_lab08_arrays.py`, and ran `ruff check src`.
- My change: Kept `tests/test_visible.py` unchanged, added the three `zscore_rows` tests to `tests/test_lab08_arrays.py`, ignored `venv/` in `.gitignore`, and filled in exact tool/URL/timestamp details per UTM citation rules before final push.
- Used in: `tests/test_lab08_arrays.py`, `.gitignore`, `README.md`, and `AI_USE_LOG.md`.

```

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
