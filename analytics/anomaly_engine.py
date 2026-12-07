#!/usr/bin/env python3
"""
NGAO Behavioral Anomaly Engine
Pure Python reference implementation for deviation scoring and collusion signals.
Designed to run offline or as a lightweight batch job.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import statistics
import json


@dataclass
class PatrolEvent:
    guard_id: str
    gfn: str
    timestamp: datetime
    checkpoint: str
    duration_minutes: float
    expected_minutes: float


@dataclass
class GuardBaseline:
    guard_id: str
    gfn: str
    avg_arrival_offset: float = 0.0
    avg_patrol_duration: float = 20.0
    checkpoint_reliability: Dict[str, float] = field(default_factory=dict)


@dataclass
class AnomalyScore:
    guard_id: str
    gfn: str
    score: float
    primary_signal: str
    severity: str  # low | medium | high


def compute_deviation(actual: float, expected: float) -> float:
    if expected == 0:
        return 0.0
    return abs(actual - expected) / expected


def score_guard(events: List[PatrolEvent], baseline: GuardBaseline) -> AnomalyScore:
    if not events:
        return AnomalyScore(baseline.guard_id, baseline.gfn, 0.0, "No data", "low")

    duration_devs = [
        compute_deviation(e.duration_minutes, e.expected_minutes or baseline.avg_patrol_duration)
        for e in events
    ]
    mean_dev = statistics.mean(duration_devs) if duration_devs else 0.0

    # Simple missed-checkpoint proxy: low reliability on any checkpoint
    reliability_penalty = 0.0
    if baseline.checkpoint_reliability:
        reliability_penalty = 1.0 - min(baseline.checkpoint_reliability.values())

    raw = (mean_dev * 60) + (reliability_penalty * 40)
    score = min(100.0, round(raw, 1))

    if score >= 75:
        severity = "high"
        signal = "Significant deviation from baseline"
    elif score >= 45:
        severity = "medium"
        signal = "Elevated variance"
    else:
        severity = "low"
        signal = "Within baseline"

    return AnomalyScore(baseline.guard_id, baseline.gfn, score, signal, severity)


def detect_collusion_pairs(
    scores: List[AnomalyScore],
    shared_shifts: Dict[str, List[str]],
    threshold: float = 70.0,
) -> List[Dict]:
    """Flag pairs that both score high and share recent shifts."""
    high = {s.guard_id: s for s in scores if s.score >= threshold}
    pairs = []
    seen = set()
    for gid, partners in shared_items():
        if gid not in high:
            continue
        for other in partners:
            if other in high:
                key = tuple(sorted([gid, other]))
                if key not in seen:
                    seen.add(key)
                    pairs.append({
                        "guards": list(key),
                        "scores": [high[key[0]].score, high[key[1]].score],
                        "type": "cluster",
                    })
    return pairs


def generate_weekly_digest(scores: List[AnomalyScore]) -> str:
    high = [s for s in scores if s.severity == "high"]
    lines = [
        "NGAO Weekly Risk Digest",
        f"Generated: {datetime.utcnow().isoformat()}Z",
        f"High-risk guards: {len(high)}",
        "",
    ]
    for s in sorted(high, key=lambda x: -x.score)[:5]:
        lines.append(f"- {s.gfn} ({s.guard_id}): {s.score} · {s.primary_signal}")
    return "\n".join(lines)


if __name__ == "__main__":
    # Demo run with synthetic data
    baseline = GuardBaseline("james-otieno", "KE-482917", avg_patrol_duration=20.0)
    events = [
        PatrolEvent("james-otieno", "KE-482917", datetime.utcnow(), "GateA", 18.0, 20.0),
        PatrolEvent("james-otieno", "KE-482917", datetime.utcnow(), "Perimeter", 22.0, 20.0),
    ]
    result = score_guard(events, baseline)
    print(json.dumps({
        "guard": result.guard_id,
        "gfn": result.gfn,
        "score": result.score,
        "severity": result.severity,
        "signal": result.primary_signal,
    }, indent=2))
