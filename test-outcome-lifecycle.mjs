// Run with node --test test-outcome-lifecycle.mjs from the repository root.
// These checks exercise the standalone JS rules. UE runtime acceptance is separate.
import test from 'node:test';
import assert from 'node:assert/strict';
import { missionOutcome, initialSides, nextPadCount } from './src/matchRules.mjs';
import { makeUnit, possess, lifeAction, advanceLife } from './src/possessionLifecycle.mjs';

test('own losses override enemy losses in all 16 root/base combinations', () => {
  for (let mask = 0; mask < 16; mask++) {
    const {player: p, enemy: e} = initialSides(50);
    [p.rootAlive, p.baseAlive, e.rootAlive, e.baseAlive] =
      [1, 2, 4, 8].map(bit => Boolean(mask & bit));
    const expected = mask === 3 ? 'victory' :
      [7, 11, 15].includes(mask) ? 'ongoing' : 'defeat';
    assert.equal(missionOutcome(p, e), expected, 'mask ' + mask);
  }
});

test('pad progression stops at 15 and sides have independent slots', () => {
  const {player, enemy} = initialSides(50);
  assert.deepEqual([5, 8, 12, 15].map(nextPadCount), [8, 12, 15, 15]);
  player.pads[0] = 'occupied';
  assert.equal(enemy.pads[0], null);
});

test('possession preserves the queen and a single lifecycle spends exactly 50', () => {
  const state = {...makeUnit('q', 'queen', 1, 1), bio: 50, seconds: 0,
    outcome: 'ongoing', allies: [makeUnit('a', 'egg', 0, 0)],
    enemy: {hp: 5, id: 'host', x: 0, z: 0}, hiveNodes: []};
  assert.equal(possess(state, 'host'), false);
  assert.equal(possess(state, 'a'), true);
  for (const [action, time, kind] of [
    ['hatch_started', 5, 'hatchling'], ['host_attached', 9, 'emerged'],
    ['burrow_started', 15, 'drone']
  ]) {
    assert.equal(lifeAction(state, state), action);
    state.seconds = time - 1;
    advanceLife(state);
    assert.notEqual(state.kind, kind);
    state.seconds = time;
    advanceLife(state);
    assert.equal(state.kind, kind);
  }
  advanceLife(state);
  assert.equal(state.hiveNodes.length, 1);
  assert.equal(state.bio, 0);
  assert.equal(possess(state, 'q'), true);
  assert.equal(state.kind, 'queen');
  assert.equal(state.allies[0].kind, 'drone');
});
