import test from 'node:test';
import assert from 'node:assert/strict';
import { initialSides, nextPadCount, missionOutcome, PAD_STAGES } from '../src/matchRules.mjs';
const alive = { rootAlive: true, baseAlive: true };
const dead = { rootAlive: false, baseAlive: false };
test('equal resources and five empty independent pads', () => {
  for (const resources of [0, 80, 100, 150]) {
    const {player, enemy} = initialSides(resources);
    assert.deepEqual(player, enemy);
    assert.equal(player.resources, resources);
    assert.deepEqual(player.pads, Array(5).fill(null));
    player.pads[0] = 'Reactor';
    assert.equal(enemy.pads[0], null);
  }
});
test('invalid resource input rejected', () => {
  for (const n of [-1, 1.5, NaN, '80', undefined]) assert.throws(() => initialSides(n), RangeError);
});
test('exact pad progression and cap', () => {
  assert.deepEqual(PAD_STAGES, [5, 8, 12, 15]);
  assert.deepEqual(PAD_STAGES.map(nextPadCount), [8, 12, 15, 15]);
  assert.throws(() => nextPadCount(6), RangeError);
});
test('starting match ongoing', () => assert.equal(missionOutcome(alive, alive), 'ongoing'));
test('enemy root alone is insufficient', () => assert.equal(missionOutcome(alive, { ...alive, rootAlive: false }), 'ongoing'));
test('enemy base alone is insufficient', () => assert.equal(missionOutcome(alive, { ...alive, baseAlive: false }), 'ongoing'));
test('victory requires both enemy structures destroyed', () => assert.equal(missionOutcome(alive, dead), 'victory'));
test('own root loss is defeat', () => assert.equal(missionOutcome({ ...alive, rootAlive: false }, alive), 'defeat'));
test('own base loss is defeat', () => assert.equal(missionOutcome({ ...alive, baseAlive: false }, alive), 'defeat'));
test('simultaneous destruction cannot award victory', () => assert.equal(missionOutcome(dead, dead), 'defeat'));
test('missing or ambiguous state rejected', () => {
  assert.throws(() => missionOutcome({}, alive), TypeError);
  assert.throws(() => missionOutcome(alive, { rootAlive: 0, baseAlive: false }), TypeError);
});
