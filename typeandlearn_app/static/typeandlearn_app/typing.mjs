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


function startTyping() {
  const targetElement = document.querySelector("[data-typing-target]");
  if (!targetElement) return;

  const target = targetElement.textContent;
  const input = document.querySelector("#typed-text");
  const form = document.querySelector("#typing-form");
  const feedback = document.querySelector("#typing-feedback");
  const progress = document.querySelector("#typing-progress");
  const checkButton = document.querySelector("#check-button");
  let submitted = false;

  progress.max = target.length;
  checkButton.hidden = true;

  function update() {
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
      form.requestSubmit();
    }
  }

  input.addEventListener("input", update);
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
