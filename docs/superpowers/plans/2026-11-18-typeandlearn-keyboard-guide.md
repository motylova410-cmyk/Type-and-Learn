# Type & Learn Keyboard Guide Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Show an original static Czech QWERTZ typing guide with colored keys and hands on the practice page.

**Architecture:** A self-contained SVG holds the keyboard, finger colors and schematic hands. The existing Django practice template references it through `{% static %}` and CSS keeps it readable within the page.

**Tech Stack:** SVG, Django template, CSS, Django `TestCase`.

**Spec:** [keyboard guide design](../specs/2026-11-18-typeandlearn-keyboard-guide-design.md)

## Global Constraints

- The guide is static. Do not change typing JavaScript, sentence selection, session state or round progression.
- Use the user's Czech QWERTZ layout. Check the key labels against [Microsoft's Czech layout](https://learn.microsoft.com/en-us/globalization/keyboards/kbdcz.html).
- Draw an original illustration, including schematic hands and matching finger/key colors. Do not copy the supplied screenshot into the product.
- No new package or online runtime service. The workspace has no Git repository; do not initialize one.
- Work in a small checkpoint and explain the visible result to the user.

## Review Focus

1. Keyboard guide absent on input/done pages: only show on practice. Task 1 template test.
2. Image path or filename wrong: practice page must reference a static file that exists. Task 1 test.
3. Czech QWERTZ key order, especially Z in the upper row and Y in the lower row: inspect the SVG against Microsoft's layout. Task 1 review.
4. Image visually unreadable at page width: inspect rendered practice page at desktop width and adjust CSS. Task 1 visual check.
5. Decorative guide must not intercept typing focus or change round flow. Task 1 regression tests and manual check.

---

## File map

- Create `typeandlearn_app/static/typeandlearn_app/keyboard-guide.svg`: original SVG keyboard and hands.
- Modify `typeandlearn_app/templates/typeandlearn_app/practice.html`: heading and image after the typing controls.
- Modify `typeandlearn_app/static/typeandlearn_app/style.css`: responsive illustration width and spacing.
- Modify `typeandlearn_app/tests/test_views.py`: assert the guide appears only on practice and has accessible alternative text.

### Task 1: Add the static guide

**Files:** create the SVG; modify the practice template, stylesheet and Django view tests above.

**Interfaces:** The practice page references `{% static 'typeandlearn_app/keyboard-guide.svg' %}`. It renders `<img>` with a Czech `alt` describing the QWERTZ keyboard and finger colors. No Python view API changes.

- [x] **Step 1: Write a failing Django test** that starts a valid lesson, fetches `/practice/`, and asserts the image URL and alt text are present; assert `/` and `/done/` do not contain the image URL.
- [x] **Step 2: Run `uv run python manage.py test typeandlearn_app.tests -v 1`.** Failed as expected because the guide was not yet in the template.
- [x] **Step 3: Create the SVG and add it to the template with CSS.** Czech QWERTZ key order was checked against Microsoft's layout; colors and schematic hands are in the original SVG.
- [x] **Step 4: Run Django, Python and Node suites plus `manage.py check`.** 12 Django, 8 Python and 4 Node tests passed. SVG parsed as XML and returned HTTP 200. Browser automation could not inspect Chrome, but the user confirmed the image is visible and its current appearance is acceptable.

## Self-review

The plan changes one independently reviewable visual component and leaves the trainer behavior intact. A browser observation is needed because an HTML test cannot judge legibility. The separate short-excerpts plan remains ready and can be executed afterward.
