#!/usr/bin/env python3
"""
NGAO Exit Risk / Silent Sabotage Scorer
Analyzes last-N-days activity for departing guards.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List
import json


@dataclass
class ActivitySignal:
    name: str
    weight: float
    triggered: bool
    detail: str


@dataclass
class ExitRiskReport:
    guard_id: str
    gfn: str
    score: float
    risk_level: str
    signals: List[ActivitySignal]
    recommendations: List[str]


def compute_exit_risk(signals: List[ActivitySignal]) -> float:
    total_weight = sum(s.weight for s in signals) or 1.0
    triggered_weight = sum(s.weight for s in signals if s.triggered)
    return round(min(100.0, (triggered_weight / total_weight) * 100), 1)


def build_report(guard_id: str, gfn: str, signals: List[ActivitySignal]) -> ExitRiskReport:
    score = compute_exit_risk(signals)
    if score >= 70:
        level = "HIGH"
        recs = [
            "Mandatory structured exit interview",
            "Immediate access/key deactivation",
            "Supervisor review of final 14-day patrol logs",
            "Notify affected client sites",
        ]
    elif score >= 40:
        level = "MEDIUM"
        recs = ["Standard handover checklist", "Supervisor debrief required"]
    else:
        level = "LOW"
        recs = ["Standard offboarding process"]

    return ExitRiskReport(guard_id, gfn, score, level, signals, recs)


if __name__ == "__main__":
    demo_signals = [
        ActivitySignal("Patrol compliance drop", 30, True, "-34% last 12 days"),
        ActivitySignal("Key register access spike", 25, True, "3 accesses in final week"),
        ActivitySignal("Equipment fault reports", 20, True, "Spike on assigned gate"),
        ActivitySignal("Missed debriefs", 15, True, "2 consecutive"),
        ActivitySignal("Uniform return delay", 10, False, "N/A"),
    ]
    report = build_report("samuel-wanyama", "KE-319204", demo_signals)
    print(json.dumps({
        "gfn": report.gfn,
        "score": report.score,
        "risk_level": report.risk_level,
        "recommendations": report.recommendations,
    }, indent=2))
