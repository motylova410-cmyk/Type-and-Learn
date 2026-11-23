# Type & Learn First Version Implementation Plan

**Nahrazeno pro webovou část:** uživatelka zvolila Django 18. 11. 2026. První úkol s dělením vět zůstává hotový; pokračování je v [plánu pro Django](2026-11-18-typeandlearn-django-first-version.md).

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local web trainer that turns a pasted short Czech text into one typing round per sentence.

**Architecture:** Streamlit handles the entry screen, validates and splits text in Python, and stores the current round index. A small JavaScript component checks keystrokes for one sentence and sends a one-time completion trigger; Python advances to the next round. No input or results are persisted.

**Tech Stack:** Python 3.15, Streamlit 1.67.0 with Components v2, JavaScript, Python `unittest`, `uv`.

**Spec:** [schválený návrh](../specs/2026-11-16-typeandlearn-first-version-design.md)

## Global Constraints

- Runs locally on the user's Windows PC, launched from VS Code; no AI API, uploaded files, or database in this version.
- Two sequential screens: paste text, then current sentence above the typing field.
- One round per sentence; include a final `.`, `?`, or `!` when present and keep an unfinished final part as its own round; Czech accents and spaces compare exactly.
- A wrong character is shown immediately and must be deleted before more input; Backspace may also remove correct characters.
- Source text is handled as text, never inserted into component HTML or JavaScript source.
- The workspace currently has no Git repository; do not initialize one merely to follow this plan. Commit steps become applicable if the user later creates one.

## Co se uživatelka naučí v Pythonu

- **Task 1:** funkce, řetězce, seznamy, podmínky, průchod textem a testování konkrétních vstupů.
- **Task 2:** spuštění webové aplikace v Pythonu, formulář, zachycení chyby a `st.session_state` pro přechod mezi dvěma obrazovkami i uchování indexu aktuální věty.
- **Task 3:** předání jedné aktuální věty z Pythonu do malé prohlížečové komponenty. Reakce na jednotlivé klávesy je v JavaScriptu, ale Python rozhoduje o dalším kole.

Po každém úkolu společně projít několik klíčových řádků, nechat uživatelku spustit funkční krok ve VS Code a ověřit konkrétní příklad. Vysvětlení a zkouška patří do úkolu před pokračováním na další.

## Review Focus

1. `např.` and other common abbreviations inside a sentence must not create an extra round. Test in Task 1.
2. A decimal number such as `3.14` must remain within one sentence. Test in Task 1.
3. Blank lines and repeated spaces must not create blank rounds. Test in Task 1.
4. A pasted HTML-looking string must render as literal text in the typing screen. Verify in Task 3.
5. Wrong letters and diacritics must block progress, while Backspace restores it. Verify in Task 3.

---

## File map

- Modify `pyproject.toml` and `uv.lock`: add the pinned Streamlit dependency to the existing learning workspace.
- Create `typeandlearn_app/__init__.py`: mark the app folder as a Python package.
- Create `typeandlearn_app/sentences.py`: normalize and split user text; no UI imports.
- Create `tests/test_typeandlearn_sentences.py`: meaningful parser cases.
- Create `typeandlearn_app/app.py`: Streamlit entry screen, validation message, session transition and new-lesson control.
- Create `.streamlit/config.toml`: bind the app to the local computer and turn off usage statistics.
- Create `typeandlearn_app/typing_component/trainer.html`, `trainer.css`, `trainer.js`: markup, styling and immediate browser-side typing behavior.
- Create `typeandlearn_app/README.md`: VS Code setup, launch, manual checks and known limits.

### Task 1: Split a pasted text into rounds

**Files:**
- Create: `typeandlearn_app/__init__.py`
- Create: `typeandlearn_app/sentences.py`
- Test: `tests/test_typeandlearn_sentences.py`

**Interfaces:**
- Consumes: a Unicode `str` pasted by the user.
- Produces: `split_sentences(text: str) -> list[str]`; raises `ValueError` with a Czech message for empty text. The returned strings include sentence-ending punctuation when present, keep a nonempty final part and have normalized internal whitespace.

- [x] **Step 1: Write the failing parser tests.** Covered `"Ahoj. Jak se máš?"`, `např.`, `tj.`, decimal points, blank input, whitespace and a final part without punctuation. Tests were added one behavior at a time as learning checkpoints.
- [x] **Step 2: Run `python -m unittest discover -s tests -v` after each new test.** Each new behavior failed for the expected reason before its implementation.
- [x] **Step 3: Implement `split_sentences(text: str) -> list[str]` in `typeandlearn_app/sentences.py`.** Normalize whitespace, scan characters for `.?!`, protect decimal points and the listed abbreviations, and keep leftover non-whitespace text as the last round.
- [x] **Step 4: Rerun the full parser test command.** Seven tests passed; a direct call with `"Ahoj."` returned one sentence.

### Task 2: Build the two-screen flow in Python

**Files:**
- Modify: `pyproject.toml`, `uv.lock`
- Create: `typeandlearn_app/app.py`
- Create: `.streamlit/config.toml`
- Create: `typeandlearn_app/README.md`

**Interfaces:**
- Consumes: `split_sentences(text: str) -> list[str]` from Task 1.
- Produces: `uv run streamlit run typeandlearn_app/app.py` opening a paste screen and, after valid input, a second screen with the first sentence and a „Nová lekce“ control. The sentence list and `current_index = 0` reside in `st.session_state` for Task 3.

- [ ] **Step 1: Add Streamlit 1.67.0** with `uv add streamlit==1.67.0`; verify `uv run python -c "import streamlit; print(streamlit.__version__)"` prints `1.67.0` on Python 3.15.
- [ ] **Step 2: Create `.streamlit/config.toml`.** Set `server.address = "127.0.0.1"` and `browser.gatherUsageStats = false` so the app stays local and does not send usage statistics.
- [ ] **Step 3: Create the Streamlit flow in `app.py`.** The first view has a text area and „Začít procvičovat“. On submit call `split_sentences`; show its Czech `ValueError` without changing views, otherwise store the resulting list and `current_index = 0` in `st.session_state`. Render only the second view with the current sentence above a placeholder for the future typing field. Add „Nová lekce“ to clear both values.
- [ ] **Step 4: Start `uv run streamlit run typeandlearn_app/app.py`.** Expected: blank input shows an error; valid text switches to the second screen with the first sentence; „Nová lekce“ returns to the first screen. Stop the server after this check.
- [ ] **Step 5: Write the initial `typeandlearn_app/README.md`.** Include `uv sync`, the local launch command, VS Code steps and the current limitation that the typing field comes in Task 3. Follow the steps from a fresh terminal. Expected: they launch the Python web flow without editing code.

### Task 3: Add immediate typing and finish the lesson

**Files:**
- Modify: `typeandlearn_app/app.py`
- Create: `typeandlearn_app/typing_component/trainer.html`
- Create: `typeandlearn_app/typing_component/trainer.css`
- Create: `typeandlearn_app/typing_component/trainer.js`
- Modify: `typeandlearn_app/README.md`

**Interfaces:**
- Consumes: the sentence list and `current_index` stored in `st.session_state` by Task 2.
- Produces: a finished typing screen. Component `data` receives only the current sentence; JavaScript owns the accepted prefix and a temporary wrong character, then emits a one-time `completed` trigger. Python increments `current_index` or displays completion. The component renders with text nodes, not HTML interpolation.

- [ ] **Step 1: Build the Streamlit Components v2 trainer.** Register markup, CSS and JavaScript from the three `typing_component` files. Put round count and current sentence above the typing field. Use DOM `textContent`/text nodes for user text. Accept one typed character at a time; on mismatch display it in red and ignore later character input until Backspace removes it. Allow Backspace through the accepted prefix. Prevent paste into the typing field. After the last character matches, emit a one-time `completed` trigger; Python increments `current_index` and rerenders with the next sentence or „Lekce dokončena“ after the last round.
- [ ] **Step 2: Run the parser tests and manual browser checks.** Run `uv run python -m unittest discover -s tests -p test_typeandlearn_sentences.py -v` and restart Streamlit. Verify a one-sentence lesson, multiple rounds, correct `.?!`, `ě` versus `e`, wrong character then Backspace, Backspace over a correct character, disabled paste into the typing field, literal rendering of `<b>text</b>`, empty input, and „Nová lekce“. Expected: all parser tests pass and each described user action behaves as in the spec.
- [ ] **Step 3: Update `typeandlearn_app/README.md` and follow it from a fresh terminal.** Replace the interim limitation with the full workflow, the no-data-upload statement, supported sentence boundaries and known edge cases. Expected: the written steps launch the app and permit finishing a short lesson without editing code.

## Self-review

Task 1 covers input preparation and its risky boundaries. Task 2 provides a working Python web flow before JavaScript is introduced. Task 3 completes the approved visual flow, immediate typing behavior and lesson completion. `split_sentences` has one name and signature throughout. The five Review Focus cases are pinned to a parser test or a manual browser check. No task builds AI or storage before the core trainer works.
