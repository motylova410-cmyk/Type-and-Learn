import assert from "node:assert/strict";
import test from "node:test";

import { evaluateInput, getOrStartTimestamp } from "../typeandlearn_app/static/typeandlearn_app/typing.mjs";

function storage() {
  const values = new Map();
  return {
    getItem: (key) => values.get(key) ?? null,
    setItem: (key, value) => values.set(key, value),
  };
}

test("correct prefix remains visible and incomplete", () => {
  assert.deepEqual(evaluateInput("Ahoj.", "Aho"), {
    visibleValue: "Aho",
    correctLength: 3,
    wrong: false,
    complete: false,
  });
});

test("wrong character remains visible and blocks later characters", () => {
  assert.deepEqual(evaluateInput("Ahoj.", "Ahoyx"), {
    visibleValue: "Ahoy",
    correctLength: 3,
    wrong: true,
    complete: false,
  });
});

test("Czech accents must match exactly", () => {
  assert.equal(evaluateInput("věta.", "veta").wrong, true);
});

test("full sentence is complete only with final punctuation", () => {
  assert.equal(evaluateInput("Ahoj.", "Ahoj").complete, false);
  assert.equal(evaluateInput("Ahoj.", "Ahoj.").complete, true);
});

test("first keystroke starts the lesson clock", () => {
  const store = storage();
  assert.equal(getOrStartTimestamp(store, "lesson-1", 1000), 1000);
});

test("later rounds and reloads keep the first keystroke time", () => {
  const store = storage();
  getOrStartTimestamp(store, "lesson-1", 1000);
  assert.equal(getOrStartTimestamp(store, "lesson-1", 9000), 1000);
});

test("a new lesson starts a new clock", () => {
  const store = storage();
  getOrStartTimestamp(store, "lesson-1", 1000);
  assert.equal(getOrStartTimestamp(store, "lesson-2", 9000), 9000);
});
