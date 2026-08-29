from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    """Sample mostly rule-consistent ordered responses with optional errors/timeouts."""

    continue_key: str = "space"
    error_rate: float = 0.15
    timeout_rate: float = 0.03
    first_selection_rt_s: float = 0.12
    inter_selection_s: float = 0.07

    def __post_init__(self) -> None:
        self._rng: Any = None
        self._trial_modes: dict[str, str] = {}

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, fb: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None
        self._trial_modes.clear()

    def act(self, obs: Observation) -> Action:
        if self._rng is None or not obs.valid_keys:
            return Action(key=None, rt_s=None, meta={"source": "algorithm_sampler", "outcome": "wait"})

        expected = [str(value) for value in list(obs.task_factors.get("expected_response", []))]
        if not expected:
            key = self.continue_key if self.continue_key in obs.valid_keys else str(obs.valid_keys[0])
            return Action(key=key, rt_s=0.08, meta={"source": "algorithm_sampler", "outcome": "continue"})

        trial_key = str(obs.trial_id)
        selection_index = int(obs.task_factors.get("selection_index", 0))
        if trial_key not in self._trial_modes:
            roll = float(self._rng.random())
            if roll < float(self.timeout_rate):
                self._trial_modes[trial_key] = "timeout"
            elif roll < float(self.timeout_rate) + float(self.error_rate):
                self._trial_modes[trial_key] = "error"
            else:
                self._trial_modes[trial_key] = "correct"

        mode = self._trial_modes[trial_key]
        if mode == "timeout" or selection_index >= len(expected):
            return Action(key=None, rt_s=None, meta={"source": "algorithm_sampler", "outcome": mode})

        key = expected[selection_index]
        if mode == "error" and selection_index == 0:
            alternatives = [str(value) for value in obs.valid_keys if str(value) != key]
            if alternatives:
                key = alternatives[0]
        rt_s = float(self.first_selection_rt_s) + selection_index * float(self.inter_selection_s)
        return Action(key=key, rt_s=rt_s, meta={"source": "algorithm_sampler", "outcome": mode})
