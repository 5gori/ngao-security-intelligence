/**
 * NGAO client-side trust score helpers (vanilla JS)
 * Fast, dependency-free utilities for demo dashboards.
 */

export function clamp(value, min = 0, max = 100) {
  return Math.min(max, Math.max(min, value));
}

export function severityFromScore(score) {
  if (score >= 75) return "high";
  if (score >= 45) return "medium";
  return "low";
}

export function colorForSeverity(severity) {
  switch (severity) {
    case "high": return "#ef4444";
    case "medium": return "#f59e0b";
    default: return "#10b981";
  }
}

/**
 * Very lightweight weighted score for demo purposes.
 * Production scoring lives in analytics/anomaly_engine.py
 */
export function computeDemoTrustScore({
  onTimeRate = 0.9,
  checkpointCompliance = 0.95,
  incidentRate = 0.05,
  tenureMonths = 12,
} = {}) {
  const base =
    onTimeRate * 35 +
    checkpointCompliance * 40 +
    (1 - incidentRate) * 15 +
    Math.min(tenureMonths / 24, 1) * 10;
  return Math.round(clamp(base));
}

export function formatGfn(gfn) {
  if (!gfn) return "—";
  return gfn.startsWith("KE-") || gfn.startsWith("GFN-") ? gfn : `KE-${gfn}`;
}
