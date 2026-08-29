from pathlib import Path

from psyflow import TaskSettings, load_config

from src.utils import build_action_trial, build_pattern_trials, score_sequence


TASK_ROOT = Path(__file__).resolve().parents[1]


def _settings():
    cfg = load_config(str(TASK_ROOT / "config" / "config.yaml"))
    return TaskSettings.from_dict(cfg["task_config"])


def test_action_trials_are_deterministic_and_preserve_published_cycles():
    settings = _settings()
    for algorithm in ("sort", "double", "hitch"):
        first = build_action_trial(settings, "123", algorithm)
        second = build_action_trial(settings, "123", algorithm)
        assert first == second
        assert len(first["demonstration"]) == 4
        assert len(first["expected_response"]) == 8
        assert first["expected_response"][:2] == first["counterbalance"]["cycle"]


def test_pattern_schedule_contains_all_published_conditions_and_lengths():
    trials = build_pattern_trials(_settings())
    assert len(trials) == 24
    assert {trial["condition"] for trial in trials} == {"copy", "translate", "integrate", "extend"}
    assert {trial["sample_code"] for trial in trials} == {
        "ABAB",
        "ABBA",
        "ABCB",
        "ABCCBA",
        "AAABBB",
        "ABBCCC",
    }
    assert all(trial["response_length"] == 12 for trial in trials if trial["condition"] == "extend")
    assert all(set(trial["alphabet"]).issubset(set(trial["response_code"])) for trial in trials if trial["condition"] == "integrate")


def test_sequence_scoring_retains_partial_response_information():
    scored = score_sequence(["A", "B", "B"], ["A", "B", "B", "A"], ["A", "B"])
    assert scored["exact_match"] is False
    assert scored["position_accuracy"] == 0.75
    assert scored["edit_distance"] == 1
    assert scored["used_all_symbols"] is True
