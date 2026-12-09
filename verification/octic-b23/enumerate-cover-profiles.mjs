import assert from "node:assert/strict";
import {readFileSync} from "node:fs";

const read = (file) => JSON.parse(readFileSync(new URL(file, import.meta.url), "utf8"));
const data = read("bezout-cover.json");
const source = read("positive-line-obstructions.json");
const scale = source.scale * 9;
const original = source.certificates.find(({corner}) => corner.every((value, i) => value === data.corner[i]));
const weights = original.weights.map((w) => w * 9);
const cover = data.covers[1].columns.map(([rat, degree, support]) => {
  const [a, b = 1] = rat.split("/").map(Number);
  assert(Number.isSafeInteger(a * 9 / b) && a * 9 / b > 0);
  return {weight: a * 9 / b, degree, support};
});
const degree = Number(process.argv[2] ?? "5");
assert(Number.isInteger(degree) && degree >= 5 && degree <= 10);
const genus = (degree - 1) * (degree - 2) / 2;
const rowOrder = (process.argv[3] ?? "34567210").split("").map(Number);
assert.deepEqual(rowOrder.toSorted(), [0, 1, 2, 3, 4, 5, 6, 7]);
const useMoments = process.argv[4] !== "--cover-only";
const grid = Array.from({length: 8}, (_, t) => Array.from({length: t + 1}, (_, x) => [x, t - x])).flat();
const totalCost = cover.reduce((sum, {weight, degree}) => sum + weight * degree, 0);
const slackBudget = degree * (totalCost - scale);
const surplus = weights.map((w, index) => cover.reduce(
  (sum, {weight, support}) => sum + (support.includes(index) ? weight : 0), -w));
assert(surplus.every((weight) => weight >= 0));
const initialRoom = cover.map((entry) => degree * entry.degree);

function rowOptions(t) {
  const indices = grid.map(([x, y], i) => x + y === t ? i : -1).filter((i) => i >= 0);
  const orders = [];
  const options = [];
  function visit(index, left, budget, weight, penalty) {
    if (index === indices.length) {
      const mult = new Map(orders);
      const hits = cover.map(({support}) => support.reduce((sum, i) => sum + (mult.get(i) ?? 0), 0));
      const first = orders.reduce((sum, [i, m]) => sum + m * grid[i][0], 0);
      const second = orders.reduce((sum, [i, m]) => sum + m * grid[i][0] ** 2, 0);
      let orientation = 0;
      for (let j = 0; j < indices.length / 2 && !orientation; j++) {
        orientation = Math.sign((mult.get(indices[j]) ?? 0) - (mult.get(indices.at(-1 - j)) ?? 0));
      }
      options.push({t, left, first, second, orientation, cost: genus - budget,
        weight, penalty, orders: orders.slice(), hits});
      return;
    }
    const point = indices[index];
    for (let m = 0; m <= Math.min(left, degree - 1); m++) {
      const cost = m * (m - 1) / 2;
      if (cost > budget || penalty + m * surplus[point] >= slackBudget) break;
      if (m) orders.push([point, m]);
      visit(index + 1, left - m, budget - cost, weight + m * weights[point], penalty + m * surplus[point]);
      if (m) orders.pop();
    }
  }
  visit(0, degree, genus, 0, 0);
  return options.sort((a, b) => b.weight - a.weight);
}

const options = rowOrder.map(rowOptions);
// For each possible remaining genus budget, bound each unassigned row statistic
// independently. This relaxation costs one small dynamic program per statistic.
const tail = Array.from({length: 9}, () => Array.from({length: genus + 1}, () => Array(cover.length + 1).fill(0)));
for (let depth = 7; depth >= 0; depth--) {
  for (let budget = 0; budget <= genus; budget++) {
    const best = tail[depth][budget];
    for (const {cost, weight, hits} of options[depth]) {
      if (cost > budget) continue;
      const next = tail[depth + 1][budget - cost];
      best[0] = Math.max(best[0], weight + next[0]);
      for (let j = 0; j < hits.length; j++) best[j + 1] = Math.max(best[j + 1], hits[j] + next[j + 1]);
    }
  }
}

const counts = Array(9).fill(0);
const picked = [];
const denseRows = [];
const fullRows = [];
const room = Array.from({length: 9}, () => new Int32Array(cover.length));
room[0].set(initialRoom);

function firstMoment() {
  const [a, b] = fullRows;
  const delta = b.t - a.t;
  return {delta, firstAt: (t) => a.first * delta + (t - a.t) * (b.first - a.first)};
}

// Two saturated restrictions fix the affine first Newton sum. A row with
// one missing intersection then has a uniquely determined remaining root.
// The resulting second Newton sums must lie on the same quadratic.
function secondMoment({delta, firstAt}) {
  const secondAt = (row) => row.second * delta ** 2 + (firstAt(row.t) - row.first * delta) ** 2;
  const [p, q, r] = denseRows;
  const u = (p.t - q.t) * (p.t - r.t);
  const v = (q.t - p.t) * (q.t - r.t);
  const w = (r.t - p.t) * (r.t - q.t);
  const pu = secondAt(p) * v * w;
  const qv = secondAt(q) * u * w;
  const rw = secondAt(r) * u * v;
  return {
    denominator: u * v * w,
    secondAt: (t) => pu * (t - q.t) * (t - r.t)
      + qv * (t - p.t) * (t - r.t) + rw * (t - p.t) * (t - q.t),
  };
}

function firstPairAgrees() {
  if (denseRows.length < 4) return true;
  const first = firstMoment();
  const {delta, firstAt} = first;
  const {denominator, secondAt} = secondMoment(first);
  for (const {t, first: knownFirst, second: knownSecond} of denseRows.slice(3)) {
    if (denominator * (knownSecond * delta ** 2 + (firstAt(t) - knownFirst * delta) ** 2) !== secondAt(t)) {
      return false;
    }
  }
  return true;
}

function momentTest(t) {
  if (!useMoments || fullRows.length < 2) return () => true;
  const first = firstMoment();
  const {delta, firstAt} = first;
  const rootSum = firstAt(t);
  if (denseRows.length < 3) return (option) => option.left !== 0 || option.first * delta === rootSum;
  const {denominator, secondAt} = secondMoment(first);
  const squareSum = secondAt(t);
  return (option) => {
    if (option.left > 1) return true;
    const missing = rootSum - option.first * delta;
    return (option.left === 1 || missing === 0)
      && denominator * (option.second * delta ** 2 + missing ** 2) === squareSum;
  };
}

function visit(depth, budget, weight, penalty, orientation) {
  counts[depth]++;
  if (depth === 8) {
    console.log(JSON.stringify(picked.flatMap((entry) => entry.orders)));
    return;
  }
  const last = room[depth];
  const next = room[depth + 1];
  const compatible = momentTest(rowOrder[depth]);
  for (const option of options[depth]) {
    const w = weight + option.weight;
    if (w + tail[depth + 1][budget][0] <= degree * scale) break;
    const left = budget - option.cost;
    const reflected = orientation || option.orientation;
    if (useMoments && reflected < 0) continue;
    if (left < 0 || w + tail[depth + 1][left][0] <= degree * scale || !compatible(option)) continue;
    const p = penalty + option.penalty;
    // Sum the forced intersection deficits and the surplus on assigned points.
    // A profile of weight strictly above its degree has total deficit strictly
    // below degree times the excess cost of the cover.
    let deficit = p;
    const optimistic = tail[depth + 1][left];
    for (let j = 0; j < cover.length; j++) {
      const remaining = last[j] - option.hits[j];
      if (remaining < 0) {
        deficit = slackBudget;
        break;
      }
      next[j] = remaining;
      if (remaining > optimistic[j + 1]) deficit += cover[j].weight * (remaining - optimistic[j + 1]);
      if (deficit >= slackBudget) break;
    }
    if (deficit >= slackBudget) continue;
    if (option.left <= 1) denseRows.push(option);
    if (option.left === 0) fullRows.push(option);
    if (!useMoments || option.left !== 0 || fullRows.length !== 2 || firstPairAgrees()) {
      picked.push(option);
      visit(depth + 1, left, w, p, reflected);
      picked.pop();
    }
    if (option.left === 0) fullRows.pop();
    if (option.left <= 1) denseRows.pop();
  }
}
assert(grid.every(([x, y], i) => weights[i] === weights[(x + y) * (x + y + 1) / 2 + y]));
visit(0, genus, 0, 0, 0);
console.error(JSON.stringify({counts, degree, rowOrder, useMoments, candidates: counts[8]}));
