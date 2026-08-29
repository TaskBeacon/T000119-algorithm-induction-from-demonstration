from __future__ import annotations

from functools import partial
from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import (
    action_demo_stimuli,
    action_response_stimuli,
    pattern_response_stimuli,
    score_sequence,
    TrialSpec,
)


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    trigger_runtime,
    block_id=None,
    block_idx=None,
):
    """Run one preplanned action or pattern-generalization trial."""
    if not isinstance(condition, TrialSpec):
        raise TypeError(f"Expected TrialSpec, got {type(condition).__name__}")
    trial = dict(condition.payload)
    family = str(trial["task_family"])
    condition_name = str(trial["condition"])
    if family not in {"action", "pattern"}:
        raise ValueError(f"Unsupported task family: {family}")

    trial_id = int(next_trial_id())
    block_id_value = str(block_id or family)
    block_idx_value = 0 if block_idx is None else int(block_idx)
    condition_id = (
        condition_name
        if family == "action"
        else f"{trial['pattern_name']}_{condition_name}"
    )
    expected = [str(value) for value in list(trial["expected_response"])]
    response_length = int(trial["response_length"])
    make_unit = partial(StimUnit, win=win, kb=kb, runtime=trigger_runtime)
    common_factors = {
        "task_family": family,
        "condition": condition_name,
        "response_length": response_length,
        "expected_response": list(expected),
    }
    if family == "pattern":
        common_factors.update(
            pattern_name=str(trial["pattern_name"]),
            sample_code=str(trial["sample_code"]),
        )

    trial_data: dict[str, Any] = {
        "trial_id": trial_id,
        "block_id": block_id_value,
        "block_idx": block_idx_value,
        "task_family": family,
        "condition": condition_name,
        "condition_id": condition_id,
        "pattern_name": str(trial.get("pattern_name", "")),
        "sample_code": str(trial.get("sample_code", "")),
        "response_code": str(trial.get("response_code", "")),
        "response_length": response_length,
        "expected_response": list(expected),
    }

    if family == "action":
        demonstration = list(trial["demonstration"])
        demo_duration = float(settings.action_demo_step_s)
        for step_index, action in enumerate(demonstration, start=1):
            demo = make_unit(unit_label=f"action_demo_step_{step_index:02d}").add_stim(
                action_demo_stimuli(stim_bank, settings, action, step_index, len(demonstration))
            )
            set_trial_context(
                demo,
                trial_id=trial_id,
                phase="action_demo_step",
                deadline_s=demo_duration,
                valid_keys=[],
                block_id=block_id_value,
                condition_id=condition_id,
                task_factors={**common_factors, "demo_step": step_index, "shown_action": dict(action)},
                stim_id="action_demo_header+bin_outline+ball_template",
            )
            demo.show(
                duration=demo_duration,
                onset_trigger=settings.triggers.get("action_demo_onset"),
            ).to_dict(trial_data)

        visuals, targets, highlights = action_response_stimuli(stim_bank, settings, trial)
        response_window = float(settings.action_response_window_s)
        response = make_unit(unit_label="action_continue").add_stim(visuals)
        set_trial_context(
            response,
            trial_id=trial_id,
            phase="action_continue",
            deadline_s=response_window,
            valid_keys=list(targets),
            block_id=block_id_value,
            condition_id=condition_id,
            task_factors={**common_factors, "counterbalance": dict(trial["counterbalance"])},
            stim_id="action_demo_strip+action_response_prompt+action_cells",
        )
        response.capture_pointer_sequence(
            targets=targets,
            max_selections=response_length,
            duration=response_window,
            onset_trigger=settings.triggers.get("action_response_onset"),
            selection_trigger=settings.triggers.get("pointer_select"),
            complete_trigger=settings.triggers.get("response_complete"),
            timeout_trigger=settings.triggers.get("response_timeout"),
            highlight_targets=highlights,
        ).to_dict(trial_data)
        offered = list(targets)
    else:
        visuals, targets, highlights = pattern_response_stimuli(stim_bank, settings, trial)
        response_window = float(settings.pattern_response_window_s)
        response = make_unit(unit_label="pattern_response").add_stim(visuals)
        set_trial_context(
            response,
            trial_id=trial_id,
            phase="pattern_response",
            deadline_s=response_window,
            valid_keys=list(targets),
            block_id=block_id_value,
            condition_id=condition_id,
            task_factors={
                **common_factors,
                "response_code": str(trial["response_code"]),
                "offered_symbols": list(targets),
            },
            stim_id="sample_pattern+response_slots+symbol_choices",
        )
        response.capture_pointer_sequence(
            targets=targets,
            max_selections=response_length,
            duration=response_window,
            onset_trigger=settings.triggers.get("pattern_response_onset"),
            selection_trigger=settings.triggers.get("pointer_select"),
            complete_trigger=settings.triggers.get("response_complete"),
            timeout_trigger=settings.triggers.get("response_timeout"),
            highlight_targets=highlights,
        ).to_dict(trial_data)
        offered = list(targets)

    selected = [str(value) for value in list(response.get_state("responses", []) or [])]
    completed = bool(response.get_state("completed", False))
    trial_data.update(
        selected_sequence=selected,
        response_times=list(response.get_state("response_times", []) or []),
        first_response_latency=response.get_state("first_rt", None),
        completion_latency=response.get_state("rt", None),
        timed_out=not completed,
        **score_sequence(selected, expected, offered),
    )

    iti_duration = float(settings.iti_s)
    iti = make_unit(unit_label="trial_iti").add_stim(stim_bank.get("blank"))
    set_trial_context(
        iti,
        trial_id=trial_id,
        phase="trial_iti",
        deadline_s=iti_duration,
        valid_keys=[],
        block_id=block_id_value,
        condition_id=condition_id,
        task_factors=common_factors,
        stim_id="blank",
    )
    iti.show(
        duration=iti_duration,
        onset_trigger=settings.triggers.get("trial_iti"),
    ).to_dict(trial_data)
    return trial_data
