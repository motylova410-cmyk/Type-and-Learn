# Type & Learn Django First Version Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local Django app that turns a pasted Czech text into one typing round per sentence.

**Architecture:** Django views and templates handle the two screens. The existing Python sentence splitter prepares the rounds; Django sessions in local SQLite hold the sentences and current index during a lesson. A small JavaScript file checks each keystroke in the browser and submits the finished sentence through a normal Django form. Django verifies it and advances the round.

**Tech Stack:** Python 3.15, Django 6.1.3, SQLite, Django templates, vanilla JavaScript, Python `unittest`, Django `TestCase`, `uv`.

**Spec:** [návrh první verze](../specs/2026-11-16-typeandlearn-first-version-design.md)

## Global Constraints

- Runs only on the user's Windows PC, launched from VS Code with `127.0.0.1`; no accounts, AI API, uploaded files or product data models.
- Two sequential screens: paste text, then current sentence above the typing field. A final completion page is shown after the last round.
- One round per sentence; include final punctuation when present. Czech accents and spaces compare exactly.
- A wrong character is shown immediately and must be deleted before more input. Backspace may also remove correct characters.
- The server verifies the complete typed sentence before incrementing the round index; the browser's completion event alone is insufficient.
- The pasted sentences are stored temporarily in a local SQLite session. Clear lesson keys after completion or when starting a new lesson. Explain in README how abandoned sessions expire and can be cleaned.
- User text is escaped by Django templates and inserted as text by JavaScript, never treated as HTML source.
- The workspace has no Git repository; do not initialize one merely to follow this plan.
- Work with the user in small checkpoints. Ask questions about project decisions, not knowledge quizzes; do not write the whole app in one turn.

## Review Focus

1. Empty and whitespace-only input must show a clear Czech error and not start a session. Covered by Task 2 tests.
2. Session missing or stale after a server restart must return to the input screen. Covered by Task 2 and Task 3 tests.
3. A forged or accidental completion POST with the wrong sentence must not advance. Covered by Task 3 tests.
4. A literal input such as `<b>Ahoj.</b>` must remain text on both screens. Covered by Task 2 test and Task 4 browser check.
5. Wrong diacritics, Backspace and paste attempts must behave as specified. Covered by Task 4 browser checks.

---

## File map

- Existing `typeandlearn_app/sentences.py` and `tests/test_typeandlearn_sentences.py`: parser and seven passing tests; do not rewrite.
- Modify `pyproject.toml` and `uv.lock`: add Django 6.1.3.
- Create `manage.py` and `typeandlearn_site/{__init__,settings,urls,wsgi,asgi}.py`: Django project and local settings.
- Create `typeandlearn_app/{apps,urls,views}.py`: Django app, routes and request handling.
- Create `typeandlearn_app/templates/typeandlearn_app/{input,practice,done}.html`: sequential screens and completion.
- Create `typeandlearn_app/static/typeandlearn_app/{typing.js,style.css}`: immediate keyboard feedback and simple layout.
- Create `typeandlearn_app/tests/__init__.py` and `test_views.py`: request, session and transition tests.
- Create or update `typeandlearn_app/README.md`: setup, launch, limitations and manual checks.

### Task 1: Reuse the existing sentence parser

**Files:** existing `typeandlearn_app/sentences.py`, `tests/test_typeandlearn_sentences.py`.

**Interfaces:** `split_sentences(text: str) -> list[str]` raises `ValueError` for blank input and returns rounds with normalized whitespace.

- [x] Seven parser tests were developed red → green on 16. 11. 2026. Last full run: `python -m unittest discover -s tests -v` passed 7 tests. Rerun before integration; report any change.

### Task 2: Start the local Django app and accept text

**Files:** `pyproject.toml`, `uv.lock`, `manage.py`, `typeandlearn_site/*.py`, `typeandlearn_app/apps.py`, `typeandlearn_app/urls.py`, `typeandlearn_app/views.py`, `typeandlearn_app/templates/typeandlearn_app/input.html`, `typeandlearn_app/templates/typeandlearn_app/practice.html`, `typeandlearn_app/tests/__init__.py`, `typeandlearn_app/tests/test_views.py`, `typeandlearn_app/README.md`.

**Interfaces:**
- `GET /` renders the input form; `POST /start/` calls `split_sentences`, stores `request.session["sentences"]` and `request.session["current_index"] = 0`, then redirects to `/practice/`.
- `GET /practice/` renders the current sentence and `current_index + 1` of `len(sentences)`; without a valid lesson it redirects to `/`. `POST /reset/` deletes the lesson keys and returns to `/`.
- The initial practice template may show the sentence above a placeholder typing field; Task 4 replaces the placeholder with the working trainer.

- [x] **Step 1: Add Django 6.1.3.** Installed by the user with `uv add django==6.1.3`; `uv run python -m django --version` printed `6.1.3`.
- [x] **Step 2: Create minimal Django project settings and routes.** Django check and sessions migration passed.
- [ ] **Step 3: Write failing Django client tests** for `GET /`, blank `POST /start/`, valid `POST /start/`, `GET /practice/` with and without a lesson, and literal HTML-looking text. Expected: named routes or views do not yet exist.
- [ ] **Step 4: Implement the views and templates** for the two initial screens using the existing splitter. On invalid input, show its error without writing session values. On valid input, store the list and index. Template output must use Django's normal autoescaping.
- [ ] **Step 5: Run `uv run python manage.py test` and the parser suite.** Expected: all new view tests and seven parser tests pass. Start `uv run python manage.py runserver 127.0.0.1:8000` and verify input → practice → input manually.
- [ ] **Step 6: Write an initial README** with VS Code setup, `uv sync`, `migrate`, `runserver`, local URL and the current limitation that keyboard checking comes later. Follow it from a fresh terminal.

### Task 3: Advance rounds safely in Python

**Files:** modify `typeandlearn_app/views.py`, `typeandlearn_app/urls.py`, `typeandlearn_app/templates/typeandlearn_app/practice.html`; create `typeandlearn_app/templates/typeandlearn_app/done.html`; modify `typeandlearn_app/tests/test_views.py`.

**Interfaces:**
- `POST /complete/` receives `typed_text` in a CSRF-protected form. It compares it exactly with `sentences[current_index]`; mismatch returns to the current round with an error and leaves the index unchanged.
- A match increments the index and redirects to `/practice/`. After the last sentence, delete the lesson keys from the session and redirect to `/done/`.
- `GET /done/` shows completion and a link to `/`; a new `POST /start/` replaces any previous lesson.

- [ ] **Step 1: Write failing Django client tests** for wrong text, correct text advancing one round, final text clearing the lesson, and a completion request without an active lesson. Include a CSRF-enabled request check for the completion form.
- [ ] **Step 2: Run `uv run python manage.py test`.** Expected: the new transition tests fail for missing behavior.
- [ ] **Step 3: Implement `POST /complete/`, `/done/` and the session updates.** Use exact Python string comparison; no custom models.
- [ ] **Step 4: Run the Django tests and parser suite.** Expected: all pass. Manually submit the current sentence through the interim form and observe the next round and completion.

### Task 4: Add immediate keyboard feedback

**Files:** `typeandlearn_app/static/typeandlearn_app/typing.js`, `typeandlearn_app/static/typeandlearn_app/style.css`; modify `typeandlearn_app/templates/typeandlearn_app/practice.html`, `input.html`, `done.html`, `typeandlearn_app/README.md`.

**Interfaces:** JavaScript receives the current sentence as literal text from the rendered page. It tracks accepted characters and one temporary wrong character, updates visible feedback after each key, blocks subsequent characters until Backspace, blocks paste, and submits the normal `POST /complete/` form with `typed_text` only when the full sentence matches.

- [ ] **Step 1: Add a small browser behavior check** for one correct sentence, wrong diacritic, Backspace after a wrong and a correct character, blocked paste, and automatic form submission after the final character. Observe it fail before adding keyboard logic.
- [ ] **Step 2: Implement the JavaScript and simple styling.** Keep the approved layout: sentence above the input; show round number, error and progress. Use `textContent` for user text and the existing Django form's CSRF token.
- [ ] **Step 3: Run Django tests, parser suite and manual browser checks** with one and several rounds, `.?!`, `<b>Ahoj.</b>`, reload during a round, and new lesson. Expected: all automated tests pass and the approved flow completes without changing code.
- [ ] **Step 4: Finalize README** with the full workflow, local-only data handling, session cleanup command (`uv run python manage.py clearsessions`) and known sentence-splitting limits. Follow its steps from a fresh terminal.

## Self-review

Task 1 is already complete and reused. Tasks 2 and 3 put meaningful application flow and progression in Python; Task 4 limits JavaScript to immediate keystroke behavior. Each session boundary and likely failure case is assigned to a test or browser check. AI, document loading, accounts and persistent progress remain outside the first version.
