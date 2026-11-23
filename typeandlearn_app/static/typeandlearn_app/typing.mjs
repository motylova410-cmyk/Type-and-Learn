export function evaluateInput(target, value) {
  for (let index = 0; index < value.length; index += 1) {
    if (value[index] !== target[index]) {
      return {
        visibleValue: value.slice(0, index + 1),
        correctLength: index,
        wrong: true,
        complete: false,
      };
    }
  }

  return {
    visibleValue: value,
    correctLength: value.length,
    wrong: false,
    complete: value === target,
  };
}

const TIMER_KEY = "typeandlearn-timer";

export function getOrStartTimestamp(storage, lessonId, now) {
  try {
    const saved = JSON.parse(storage.getItem(TIMER_KEY));
    if (saved?.lessonId === lessonId && Number.isFinite(saved.startedAt) && saved.startedAt <= now) {
      return saved.startedAt;
    }
    storage.setItem(TIMER_KEY, JSON.stringify({ lessonId, startedAt: now }));
  } catch {
    // A blocked sessionStorage must not prevent typing.
  }
  return now;
}


function startTyping() {
  const targetElement = document.querySelector("[data-typing-target]");
  if (!targetElement) return;

  const target = targetElement.textContent;
  const input = document.querySelector("#typed-text");
  const form = document.querySelector("#typing-form");
  const feedback = document.querySelector("#typing-feedback");
  const progress = document.querySelector("#typing-progress");
  const checkButton = document.querySelector("#check-button");
  const elapsedInput = document.querySelector("#elapsed-ms");
  const lessonId = form.dataset.lessonId;
  let submitted = false;
  let firstKeystrokeAt = null;

  progress.max = target.length;
  checkButton.hidden = true;

  function update(now = null) {
    const state = evaluateInput(target, input.value);
    input.value = state.visibleValue;
    input.classList.toggle("has-error", state.wrong);
    feedback.textContent = state.wrong ? "Překlep oprav klávesou Backspace." : "";
    progress.value = state.correctLength;

    const correct = document.createElement("span");
    correct.className = "correct-text";
    correct.textContent = target.slice(0, state.correctLength);

    const remaining = document.createElement("span");
    remaining.className = state.wrong ? "remaining-text expected-error" : "remaining-text";
    remaining.textContent = target.slice(state.correctLength);

    targetElement.replaceChildren(correct, remaining);

    if (state.complete && !submitted) {
      submitted = true;
      if (firstKeystrokeAt !== null) {
        elapsedInput.value = Math.max(0, now - firstKeystrokeAt);
      }
      form.requestSubmit();
    }
  }

  input.addEventListener("input", () => {
    const now = Date.now();
    if (input.value && firstKeystrokeAt === null) {
      try {
        firstKeystrokeAt = getOrStartTimestamp(sessionStorage, lessonId, now);
      } catch {
        firstKeystrokeAt = now;
      }
    }
    update(now);
  });
  input.addEventListener("paste", (event) => event.preventDefault());
  input.addEventListener("drop", (event) => event.preventDefault());
  input.addEventListener("beforeinput", (event) => {
    if (event.inputType === "insertFromPaste" || event.inputType === "insertFromDrop") {
      event.preventDefault();
    }
  });

  update();
}

if (typeof document !== "undefined") {
  startTyping();
}
