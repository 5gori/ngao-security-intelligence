/**
 * NGAO shared TypeScript types
 * Used by frontend modules and future API contracts.
 */

export type Severity = "low" | "medium" | "high";

export interface GuardProfile {
  id: string;
  gfn: string;
  fullName: string;
  site: string;
  shift: string;
  trustScore: number;
  status: "active" | "locked" | "expired";
  goodConductExpiry: string;
  medicalExpiry: string;
  trainingStatus: "current" | "expired" | "pending";
}

export interface OccurrenceEntry {
  id: string;
  timestamp: string;
  guardGfn: string;
  type: "patrol" | "visitor" | "alarm" | "equipment" | "other";
  description: string;
  gps?: { lat: number; lng: number };
  isGap?: boolean;
}

export interface AnomalyResult {
  guardId: string;
  gfn: string;
  score: number;
  severity: Severity;
  primarySignal: string;
}

export interface CollusionPair {
  guards: [string, string];
  scores: [number, number];
  type: "cluster" | "lone_wolf";
}

export interface ExitRiskReport {
  guardId: string;
  gfn: string;
  score: number;
  riskLevel: "LOW" | "MEDIUM" | "HIGH";
  recommendations: string[];
}
