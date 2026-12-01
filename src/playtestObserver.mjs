// Opt-in, local-only evidence recorder. No networking, raw input, microphone or desktop access.
// Call captureMark immediately after rendering the game frame, using an authoritative state snapshot.
const TOKEN = /^[A-Za-z0-9_.:-]{1,80}$/;
const token = (v) => typeof v === 'string' && TOKEN.test(v);
const finite = (v) => typeof v === 'number' && Number.isFinite(v);
const natural = (v) => Number.isSafeInteger(v) && v >= 0;
const MODES = new Set(['immersive', 'strategic']);
const EVENTS = new Set(['command', 'combat', 'economy', 'construction', 'mission', 'mode', 'error']);
export function createPlaytestObserver({ revision, sessionId, now = () => performance.now(), maxEvents = 256, maxAgeMs = 30000 } = {}) {
  if (!token(revision) || !token(sessionId) || !Number.isSafeInteger(maxEvents) || maxEvents < 1 || maxEvents > 1024 || !finite(maxAgeMs) || maxAgeMs < 1 || maxAgeMs > 120000) throw new TypeError('Invalid observer configuration');
  let enabled = false, events = [], start = 0;
  const elapsed = () => Math.max(0, now() - start);
  function prune(t) { events = events.filter(e => e.ms >= t - maxAgeMs).slice(-maxEvents); }
  return {
    enable() { if (!enabled) { start = now(); events = []; enabled = true; } },
    disable() { enabled = false; events = []; },
    record({ tick, kind, action, result, entityId } = {}) {
      if (!enabled || !natural(tick) || !EVENTS.has(kind) || !token(action) || !token(result) || (entityId !== undefined && !token(entityId))) return false;
      const ms = elapsed();
      events.push({ ms, tick, kind, action, result, ...(entityId === undefined ? {} : { entityId }) });
      prune(ms); return true;
    },
    captureMark({ tick, mode, missionId, camera, resources, unitCount, padCount, outcome }, canvas) {
      if (!enabled) return null;
      if (!natural(tick) || !MODES.has(mode) || !token(missionId) || !Array.isArray(camera) || camera.length !== 3 || !camera.every(finite) || !natural(resources) || !natural(unitCount) || ![5,8,12,15].includes(padCount) || !['ongoing','victory','defeat','timeout'].includes(outcome)) throw new TypeError('Invalid game snapshot');
      const ms = elapsed(); prune(ms);
      const report = { schema: 'hivefall.playtest.v1', revision, sessionId, ms, state: { tick, mode, missionId, camera: [...camera], resources, unitCount, padCount, outcome }, events: events.map(e => ({...e})), frame: null, frameStatus: 'not_requested' };
      if (canvas) {
        try {
          if (!natural(canvas.width) || !natural(canvas.height) || !canvas.width || !canvas.height) throw new Error('Invalid canvas');
          const scale = Math.min(1, 1280 / canvas.width, 720 / canvas.height);
          const target = canvas.ownerDocument.createElement('canvas');
          target.width = Math.max(1, Math.round(canvas.width * scale));
          target.height = Math.max(1, Math.round(canvas.height * scale));
          target.getContext('2d').drawImage(canvas, 0, 0, target.width, target.height);
          const data = target.toDataURL('image/png');
          if (!data.startsWith('data:image/png;base64,') || data.length > 5000000) throw new Error('Frame unavailable or too large');
          report.frame = { kind: 'game_canvas', width: target.width, height: target.height, data };
          report.frameStatus = 'captured';
        } catch { report.frameStatus = 'unavailable'; }
      }
      return report;
    }
  };
}
