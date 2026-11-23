# Type & Learn Short Excerpts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn a pasted Czech text into a lesson of up to five selected excerpts, each 3–5 words long.

**Architecture:** A pure Python selector prepares excerpts from the source text. The existing Django `start_view` stores those excerpts in the session instead of all sentences; the practice screen and keyboard behavior remain as they are.

**Tech Stack:** Python 3.15, Django 6.1.3, standard library, `unittest`, Django `TestCase`.

**Spec:** [short excerpt design](../specs/2026-11-18-typeandlearn-short-excerpts-design.md)

## Global Constraints

- Run locally on the user's PC. No paid API, external request, model download or new Python dependency.
- Use only contiguous words from the Czech source; no paraphrasing. Each round has 3–5 words and at most five rounds.
- Keep selected excerpts in source order, without overlap. Trim punctuation at a cut edge; keep internal punctuation and Czech diacritics.
- Preserve the existing typing screen, correction behavior, session progression and reset button.
- The user wants small steps and project questions, not knowledge quizzes. There is no Git repository in this workspace, so do not initialize one or add commit steps.

## Review Focus

1. Whitespace-only or fewer than three words: show a Czech error and do not create a lesson. Task 1 and Task 2 tests.
2. Source with fewer than five usable excerpts: create fewer rounds rather than duplicates. Task 1 test.
3. Long Czech sentences: every selected excerpt remains 3–5 words. Task 1 sample test.
4. Commas and sentence punctuation: excerpts remain literal source substrings after trimming cut edges. Task 1 test.
5. Existing completion and reset routes: Django still advances exactly one excerpt and clears the lesson. Task 2 integration tests.

---

## File map

- Create `typeandlearn_app/excerpts.py`: pure `select_excerpts(text: str, limit: int = 5) -> list[str]`.
- Create `tests/test_typeandlearn_excerpts.py`: selector tests and the user's example paragraph.
- Modify `typeandlearn_app/views.py`: call the selector in `start_view`.
- Modify `typeandlearn_app/tests/test_views.py`: update old full-sentence expectations and verify the new session content and existing progression.
- Modify `typeandlearn_app/templates/typeandlearn_app/input.html`: explain excerpt selection and rename the start button.
- Modify `typeandlearn_app/README.md`: explain the new workflow and its limits.

### Task 1: Select short excerpts in Python

**Files:** create `typeandlearn_app/excerpts.py`, `tests/test_typeandlearn_excerpts.py`.

**Interfaces:** `select_excerpts(text: str, limit: int = 5) -> list[str]` returns 1–5 nonoverlapping, source-ordered excerpts of 3–5 words; raises `ValueError` with a Czech message if the normalized text has fewer than three words.

- [x] **Step 1: Write failing `unittest` tests.** Covered short and invalid input, length, maximum five rounds, source order, no overlap, punctuation and the supplied paragraph.
- [x] **Step 2: Run `uv run python -m unittest discover -s tests -p test_typeandlearn_excerpts.py -v`.** Failed as expected because `select_excerpts` did not exist.
- [x] **Step 3: Implement `select_excerpts` in `typeandlearn_app/excerpts.py`.** Local deterministic scoring favors recurring themes and natural phrase boundaries.
- [x] **Step 4: Run the selector tests and the full Python unittest suite.** 6 selector and 14 total Python tests pass. The supplied paragraph yields five 3–5-word excerpts close to the approved example.

### Task 2: Use excerpts as the lesson

**Files:** modify `typeandlearn_app/views.py`, `typeandlearn_app/tests/test_views.py`, `typeandlearn_app/templates/typeandlearn_app/input.html`, `typeandlearn_app/README.md`.

**Interfaces:** `POST /start/` calls `select_excerpts(text)` and stores its return value in `session["sentences"]` with `session["current_index"] = 0`. Existing `/practice/`, `/complete/`, `/reset/` interfaces remain unchanged.

- [x] **Step 1: Update Django tests first.** Tests cover short excerpts, two-word errors, progression, wrong-text preservation, completion and reset.
- [x] **Step 2: Run `uv run python manage.py test typeandlearn_app.tests -v 1`.** Six tests failed as expected against full-sentence behavior.
- [x] **Step 3: Switch `start_view` to the selector and update the input copy and README.** Practice copy also says „úryvek“ to match the new round content.
- [x] **Step 4: Run Django, Python and Node test suites plus `manage.py check`.** Automated checks passed (14 Django, 17 Python, 4 Node; clean system check). Live HTTP verified first and second excerpt. User confirmed the resulting lesson and app work as expected.

**Review fixes:** A fresh reviewer found that a valid three-word input could be rejected, punctuation could be counted as a word, and duplicate source sentences could create duplicate rounds. Each case received a failing test before the fix. Final automated run: 14 Django, 17 Python and 4 Node tests pass; `manage.py check` is clean. Ruling: when all sentences have fewer than three words, use one 3–5-word span across sentence boundaries so the stated three-word minimum remains true; this may be a less natural excerpt. Minor follow-ups: a direct selector call with `limit > 5` can exceed five rounds; the current static guide has two Enter labels and no thumb color for the space bar. Neither changes the web form's default five-round limit or the user's approved current illustration.

## Self-review

The selector is independently testable before Django changes. Existing session and typing code remain intact. Tests cover the short-input boundary, exact 3–5-word range, maximum five rounds, source order, no overlap, punctuation and the existing completion flow. The scoring heuristic is intentionally simple and cannot guarantee a semantic summary; the user's paragraph provides a concrete quality check.
