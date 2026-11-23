import assert from "node:assert/strict";
import test from "node:test";

import { evaluateInput } from "../typeandlearn_app/static/typeandlearn_app/typing.mjs";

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
