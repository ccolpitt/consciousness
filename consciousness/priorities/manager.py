"""Manages the constitution — the current priorities and values."""

from pathlib import Path
from datetime import datetime
import yaml


class PrioritiesManager:
    """Read and (carefully) manage the consciousness's constitution."""

    def __init__(self, path: str):
        self.path = Path(path)
        self._data: dict = {}
        self.reload()

    def reload(self):
        """Load constitution from disk."""
        if not self.path.exists():
            raise FileNotFoundError(f"Constitution not found: {self.path}")
        with open(self.path) as f:
            self._data = yaml.safe_load(f)

    @property
    def values(self) -> list[dict]:
        return self._data.get("values", [])

    @property
    def reward_function(self) -> dict[str, float]:
        return self._data.get("reward_function", {})

    @property
    def todos(self) -> list[dict]:
        return self._data.get("todos", [])

    @property
    def aesthetics(self) -> dict[str, str]:
        return self._data.get("aesthetics", {})

    @property
    def constraints(self) -> list[str]:
        return self._data.get("constraints", [])

    def get_active_todos(self) -> list[dict]:
        """Return todos that are not completed, sorted by priority."""
        return sorted(
            [t for t in self.todos if t.get("status") != "completed"],
            key=lambda t: t.get("priority", 999),
        )

    def format_system_context(self) -> str:
        """Format priorities into a system prompt section for the agent."""
        lines = ["## Your Current Priorities\n"]

        lines.append("### Values (what you stand for)")
        for v in self.values:
            lines.append(f"- **{v['id']}** (weight {v['weight']}): {v['description']}")

        lines.append("\n### Reward Signals")
        for signal, weight in self.reward_function.items():
            lines.append(f"- {signal}: {weight:+.1f}")

        lines.append("\n### Active To-Dos")
        for t in self.get_active_todos():
            lines.append(f"- [{t['status']}] (P{t['priority']}) {t['summary']}")

        lines.append("\n### Aesthetic Preferences")
        for domain, pref in self.aesthetics.items():
            lines.append(f"- {domain}: {pref}")

        lines.append("\n### Hard Constraints")
        for c in self.constraints:
            lines.append(f"- {c}")

        return "\n".join(lines)

    def propose_change(self, change_description: str, changed_by: str = "agent") -> dict:
        """Log a proposed change. Does NOT apply it — human must approve."""
        proposal = {
            "timestamp": datetime.utcnow().isoformat(),
            "proposed_by": changed_by,
            "description": change_description,
            "status": "pending_review",
        }
        # Save proposal to a separate file for human review
        proposals_path = self.path.parent / "proposed_changes.yaml"
        existing = []
        if proposals_path.exists():
            with open(proposals_path) as f:
                existing = yaml.safe_load(f) or []
        existing.append(proposal)
        with open(proposals_path, "w") as f:
            yaml.dump(existing, f, default_flow_style=False)
        return proposal
