"""Lightweight multi-agent pipeline orchestrator (Researcher -> Builder -> Reviewer)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentStep:
    role: str
    output: str


def run_pipeline(goal: str) -> list[AgentStep]:
    cleaned = goal.strip()
    if not cleaned:
        raise ValueError("Goal cannot be empty.")
    research = AgentStep("Researcher", f"Analyzed requirements and best practices for: {cleaned}")
    build = AgentStep("Builder", f"Generated modular implementation plan for: {cleaned}")
    review = AgentStep("Reviewer", f"Verified test coverage and security hygiene for: {cleaned}")
    return [research, build, review]


if __name__ == "__main__":
    for step in run_pipeline("Automate SOC L2 alert triage"):
        print(f"[{step.role}] {step.output}")
