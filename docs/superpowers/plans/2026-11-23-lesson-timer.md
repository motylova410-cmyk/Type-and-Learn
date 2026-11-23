# Lesson Timer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Show elapsed time from the first typed character to the last correct character of a lesson.

**Architecture:** Django gives each lesson a UUID. The practice page's JavaScript keeps the first input timestamp in `sessionStorage` under that UUID and posts elapsed milliseconds on completion. Django validates and formats the result on the final round, then shows it on the done page.

**Tech Stack:** Django 6.1.3, Python 3.15, browser JavaScript, Node tests.

**Spec:** `docs/superpowers/specs/2026-11-23-lesson-timer-design.md`

## Global Constraints

- The timer includes all time between first and last keystrokes, including idle time.
- A new lesson starts a new timer; reloads within one lesson retain the start.
- Lessons without JavaScript still complete, without a displayed time.
- Do not add history or WPM.

## Review Focus

- A page load with an empty input must not start the timer.
- A wrong first character must start the timer.
- Reloading the practice page must preserve the first timestamp.
- A new lesson must ignore the previous lesson's timestamp.
- Missing or malformed elapsed time must not break lesson completion.

---

### Task 1: Capture time across rounds

**Files:** Modify `typeandlearn_app/static/typeandlearn_app/typing.mjs`, `typeandlearn_app/templates/typeandlearn_app/practice.html`, `typeandlearn_app/views.py`; test `tests/test_typing.mjs` and `typeandlearn_app/tests/test_views.py`.

**Interfaces:** `getOrStartTimestamp(storage, lessonId, now)` returns the first timestamp, replacing a record for another lesson. A hidden `elapsed_ms` field receives elapsed milliseconds when the target is completed. `practice_view` supplies `lesson_id`; `start_view` creates it.

- [x] Add failing JavaScript tests for first input, reload, and a new lesson.
- [x] Run `node --test tests/test_typing.mjs` and observe the failure.
- [x] Implement timestamp storage and hidden elapsed value; create the lesson UUID in Django.
- [x] Run the Node tests and Django view tests; observe passing results.

### Task 2: Show the result and clean up

**Files:** Modify `typeandlearn_app/views.py`, `typeandlearn_app/templates/typeandlearn_app/done.html`, `typeandlearn_app/static/typeandlearn_app/typing.mjs`, `typeandlearn_app/README.md`; test `typeandlearn_app/tests/test_views.py`.

**Interfaces:** `complete_view` accepts integer `elapsed_ms` from 0 through 86,400,000 on the last valid round; `done_view` formats it as `m:ss`. The done page removes the browser timer record.

- [x] Add failing Django tests for valid, missing, and malformed time; verify reset removes timing state.
- [x] Run `python manage.py test typeandlearn_app.tests` and observe the failure.
- [x] Implement validation, display, reset, and a short README explanation.
- [x] Run Django and Node suites plus `manage.py check`; observe passing results.
- [x] Commit the feature on `feature/lesson-timer` and push the branch.

