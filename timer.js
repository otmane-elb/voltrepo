// Pure timing logic, kept apart from the page so `node test.js` can check it.
function buildPlan({ work, rest, rounds, prepare = 10 }) {
  const plan = [{ kind: 'prepare', secs: prepare, round: 1 }];
  for (let r = 1; r <= rounds; r++) {
    plan.push({ kind: 'work', secs: work, round: r });
    if (rest > 0 && r < rounds) plan.push({ kind: 'rest', secs: rest, round: r });
  }
  return plan;
}
// Position from elapsed time, so a throttled background tab never drifts.
function positionAt(plan, elapsed) {
  let end = 0;
  for (let i = 0; i < plan.length; i++) {
    end += plan[i].secs;
    if (elapsed < end) return { i, left: end - elapsed, ...plan[i] };
  }
  return { i: plan.length, left: 0, kind: 'done' };
}
const totalSecs = (plan) => plan.reduce((s, p) => s + p.secs, 0);
const clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
if (typeof module !== 'undefined') module.exports = { buildPlan, positionAt, totalSecs, clock };
