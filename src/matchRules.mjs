// Pure rule candidate; not yet wired into the preserved React prototype.
export const PAD_STAGES = Object.freeze([5, 8, 12, 15]);

export function initialSides(resources) {
  if (!Number.isSafeInteger(resources) || resources < 0) throw new RangeError('Invalid resources');
  const side = () => ({ resources, rootAlive: true, baseAlive: true, pads: Array(5).fill(null) });
  return { player: side(), enemy: side() };
}

export function nextPadCount(count) {
  const i = PAD_STAGES.indexOf(count);
  if (i < 0) throw new RangeError('Invalid pad count');
  return PAD_STAGES[Math.min(i + 1, PAD_STAGES.length - 1)];
}

export function missionOutcome(player, enemy) {
  for (const side of [player, enemy]) {
    if (!side || typeof side.rootAlive !== 'boolean' || typeof side.baseAlive !== 'boolean') {
      throw new TypeError('Explicit root and base state required');
    }
  }
  // Owner requires surviving own root and base to win. Simultaneous loss is not a win.
  if (!player.rootAlive || !player.baseAlive) return 'defeat';
  if (!enemy.rootAlive && !enemy.baseAlive) return 'victory';
  return 'ongoing';
}
