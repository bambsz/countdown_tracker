const test = require("node:test");
const assert = require("node:assert/strict");
const { calculate } = require("./countdown.js");
for (const [y,m,d,v] of [
  [2026,12,26,[129,18,3,87]],
  [2026,12,27,[128,18,2,87]],
  [2027,4,30,[4,0,4,1]],
  [2027,5,3,[1,0,1,0]],
  [2027,5,4,[0,0,0,0]],
  [2027,5,5,[0,0,0,0]],
  [2027,4,27,[7,1,0,4]]
]) {
  test(`${y}-${m}-${d}`, () => {
    assert.deepEqual(Object.values(calculate(new Date(y,m-1,d))),v);
  });
}
