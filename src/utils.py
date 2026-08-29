from __future__ import annotations

import hashlib
import random
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class TrialSpec:
    """Hashable BlockUnit condition with a preplanned task payload."""

    uid: str
    payload: dict[str, Any] = field(compare=False, hash=False, repr=False)

    def __str__(self) -> str:
        return str(self.payload["condition"])


def _mapping(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return {str(key): item for key, item in value.items()}
    raise TypeError(f"Expected mapping, got {type(value).__name__}")


def _stable_seed(base_seed: int, *parts: object) -> int:
    payload = "|".join([str(base_seed), *(str(part) for part in parts)])
    digest = hashlib.blake2b(payload.encode("utf-8"), digest_size=8).digest()
    return int.from_bytes(digest, byteorder="big", signed=False)


def _action_id(colors: list[str], count: int, side: str) -> str:
    return f"{'+'.join(colors)}_{int(count)}_{side}"


def _action_spec(colors: list[str], count: int, side: str) -> dict[str, Any]:
    return {
        "id": _action_id(colors, count, side),
        "colors": list(colors),
        "count": int(count),
        "side": str(side),
    }


def build_action_trial(settings: Any, subject_id: object, algorithm: str) -> dict[str, Any]:
    """Preplan one counterbalanced action-demonstration trial."""
    algorithm = str(algorithm)
    if algorithm not in {"sort", "double", "hitch"}:
        raise ValueError(f"Unsupported action algorithm: {algorithm}")

    colors_cfg = _mapping(settings.action_colors)
    first = str(_mapping(colors_cfg["first"])["name"])
    second = str(_mapping(colors_cfg["second"])["name"])
    hitch_color = str(_mapping(colors_cfg["hitch"])["name"])
    rng = random.Random(_stable_seed(int(settings.overall_seed), subject_id, algorithm))

    ordered_colors = [first, second]
    if rng.randrange(2):
        ordered_colors.reverse()
    sides = ["left", "right"]
    if rng.randrange(2):
        sides.reverse()

    if algorithm == "sort":
        cycle = [
            _action_spec([ordered_colors[0]], 1, sides[0]),
            _action_spec([ordered_colors[1]], 1, sides[1]),
        ]
        options = [
            _action_spec([color], 1, side)
            for side in ("left", "right")
            for color in (first, second)
        ]
    elif algorithm == "double":
        counts = [1, 2]
        if rng.randrange(2):
            counts.reverse()
        cycle = [
            _action_spec([ordered_colors[0]], counts[0], sides[0]),
            _action_spec([ordered_colors[1]], counts[1], sides[1]),
        ]
        options = [
            _action_spec([color], count, side)
            for side in ("left", "right")
            for color in (first, second)
            for count in (1, 2)
        ]
    else:
        cycle = [
            _action_spec([ordered_colors[0], hitch_color], 2, sides[0]),
            _action_spec([ordered_colors[1], hitch_color], 2, sides[1]),
        ]
        options = [
            _action_spec(colors, len(colors), side)
            for side in ("left", "right")
            for colors in ([first], [first, hitch_color], [second], [second, hitch_color])
        ]

    demo_steps = int(settings.action_demo_steps)
    response_steps = int(settings.action_response_steps)
    demonstration = [dict(cycle[index % len(cycle)]) for index in range(demo_steps)]
    expected = [cycle[(demo_steps + index) % len(cycle)]["id"] for index in range(response_steps)]
    return {
        "task_family": "action",
        "condition": algorithm,
        "algorithm": algorithm,
        "demonstration": demonstration,
        "options": options,
        "response_length": response_steps,
        "expected_response": expected,
        "counterbalance": {
            "start_color": ordered_colors[0],
            "color_side_map": {ordered_colors[0]: sides[0], ordered_colors[1]: sides[1]},
            "cycle": [item["id"] for item in cycle],
        },
    }


def _repeat_to_length(code: str, length: int) -> str:
    if not code:
        raise ValueError("Pattern code cannot be empty")
    return "".join(code[index % len(code)] for index in range(int(length)))


def build_pattern_trials(settings: Any) -> list[dict[str, Any]]:
    """Preplan the fixed Experiment 2 pattern-by-generalization schedule."""
    bank = _mapping(settings.pattern_bank)
    sample_alphabet = _mapping(settings.sample_alphabet)
    transfer_alphabet = _mapping(settings.transfer_alphabet)
    conditions = [str(value) for value in list(settings.generalization_conditions)]
    trials: list[dict[str, Any]] = []

    for pattern_name in [str(value) for value in list(settings.pattern_names)]:
        pattern = _mapping(bank[pattern_name])
        sample_code = str(pattern["sample_code"])
        integrate_code = str(pattern["integrate_code"])
        base_letters = list(dict.fromkeys(sample_code))
        for condition in conditions:
            if condition == "copy":
                response_code = sample_code
                alphabet = {letter: _mapping(sample_alphabet[letter]) for letter in base_letters}
            elif condition == "translate":
                response_code = sample_code
                alphabet = {letter: _mapping(transfer_alphabet[letter]) for letter in base_letters}
            elif condition == "integrate":
                response_code = integrate_code
                response_letters = list(dict.fromkeys(integrate_code))
                alphabet = {letter: _mapping(transfer_alphabet[letter]) for letter in response_letters}
            elif condition == "extend":
                response_code = _repeat_to_length(sample_code, int(settings.extend_length))
                alphabet = {letter: _mapping(transfer_alphabet[letter]) for letter in base_letters}
            else:
                raise ValueError(f"Unsupported generalization condition: {condition}")

            trials.append(
                {
                    "task_family": "pattern",
                    "condition": condition,
                    "pattern_name": pattern_name,
                    "sample_code": sample_code,
                    "sample_alphabet": {
                        letter: _mapping(sample_alphabet[letter]) for letter in base_letters
                    },
                    "response_code": response_code,
                    "alphabet": alphabet,
                    "response_length": len(response_code),
                    "expected_response": list(response_code),
                }
            )
    return trials


def build_trial_blocks(settings: Any, subject_id: object) -> tuple[list[TrialSpec], list[TrialSpec]]:
    actions = [
        TrialSpec(
            uid=f"action_{algorithm}",
            payload=build_action_trial(settings, subject_id, algorithm),
        )
        for algorithm in [str(value) for value in list(settings.action_algorithms)]
    ]
    patterns = [
        TrialSpec(
            uid=f"pattern_{trial['pattern_name']}_{trial['condition']}",
            payload=trial,
        )
        for trial in build_pattern_trials(settings)
    ]
    return actions, patterns


def _color_lookup(settings: Any) -> dict[str, str]:
    colors = _mapping(settings.action_colors)
    return {
        str(_mapping(spec)["name"]): str(_mapping(spec)["color"])
        for spec in colors.values()
    }


def _centers(count: int, *, max_width: float, preferred_spacing: float) -> list[float]:
    count = int(count)
    if count <= 0:
        return []
    if count == 1:
        return [0.0]
    spacing = min(float(preferred_spacing), float(max_width) / float(count - 1))
    start = -spacing * (count - 1) / 2.0
    return [start + index * spacing for index in range(count)]


def _ball_group(stim_bank, colors: list[str], count: int, center: tuple[float, float], color_map: dict[str, str], radius: float = 20.0) -> list:
    expanded = list(colors)
    if len(expanded) == 1 and int(count) > 1:
        expanded = expanded * int(count)
    x_positions = _centers(len(expanded), max_width=150.0, preferred_spacing=48.0)
    return [
        stim_bank.rebuild(
            "ball_template",
            update_cache=False,
            radius=radius,
            pos=[float(center[0]) + x_offset, float(center[1])],
            fillColor=color_map[color],
            lineColor="#263238",
        )
        for color, x_offset in zip(expanded, x_positions)
    ]


def action_demo_stimuli(stim_bank, settings: Any, action: Mapping[str, Any], step_index: int, total_steps: int) -> list:
    side = str(action["side"])
    x_center = -270.0 if side == "left" else 270.0
    color_map = _color_lookup(settings)
    stimuli = [
        stim_bank.get_and_format("action_demo_header", step=int(step_index), total=int(total_steps)),
        stim_bank.rebuild("bin_outline", update_cache=False, pos=[-270, -45]),
        stim_bank.rebuild("bin_outline", update_cache=False, pos=[270, -45]),
        stim_bank.rebuild("bin_label", update_cache=False, text=str(_mapping(settings.side_labels)["left"]), pos=[-270, 145]),
        stim_bank.rebuild("bin_label", update_cache=False, text=str(_mapping(settings.side_labels)["right"]), pos=[270, 145]),
    ]
    stimuli.extend(
        _ball_group(
            stim_bank,
            [str(value) for value in list(action["colors"])],
            int(action["count"]),
            (x_center, -45.0),
            color_map,
            radius=30.0,
        )
    )
    return stimuli


def _small_action_token(stim_bank, settings: Any, action: Mapping[str, Any], center: tuple[float, float]) -> list:
    color_map = _color_lookup(settings)
    stimuli = _ball_group(
        stim_bank,
        [str(value) for value in list(action["colors"])],
        int(action["count"]),
        center,
        color_map,
        radius=15.0,
    )
    side_label = str(_mapping(settings.side_labels)[str(action["side"])])
    stimuli.append(stim_bank.rebuild("demo_side_label", update_cache=False, text=side_label, pos=[center[0], center[1] - 34]))
    return stimuli


def action_response_stimuli(stim_bank, settings: Any, trial: Mapping[str, Any]) -> tuple[list, dict[str, Any], dict[str, Any]]:
    stimuli = [
        stim_bank.get("action_response_prompt"),
        stim_bank.rebuild("bin_label", update_cache=False, text=str(_mapping(settings.side_labels)["left"]), pos=[-300, 115]),
        stim_bank.rebuild("bin_label", update_cache=False, text=str(_mapping(settings.side_labels)["right"]), pos=[300, 115]),
    ]
    demo_x = _centers(len(trial["demonstration"]), max_width=780.0, preferred_spacing=220.0)
    for x_pos, action in zip(demo_x, trial["demonstration"]):
        stimuli.extend(_small_action_token(stim_bank, settings, action, (x_pos, 245.0)))

    targets: dict[str, Any] = {}
    highlights: dict[str, Any] = {}
    grouped = {
        side: [item for item in trial["options"] if str(item["side"]) == side]
        for side in ("left", "right")
    }
    color_map = _color_lookup(settings)
    for side, x_pos in (("left", -300.0), ("right", 300.0)):
        options = grouped[side]
        y_positions = _centers(len(options), max_width=250.0, preferred_spacing=76.0)
        for y_offset, action in zip(reversed(y_positions), options):
            y_pos = -80.0 + y_offset
            action_id = str(action["id"])
            cell = stim_bank.rebuild("action_cell", update_cache=False, pos=[x_pos, y_pos])
            highlight = stim_bank.rebuild("action_highlight", update_cache=False, pos=[x_pos, y_pos])
            targets[action_id] = cell
            highlights[action_id] = highlight
            stimuli.append(cell)
            stimuli.extend(
                _ball_group(
                    stim_bank,
                    [str(value) for value in list(action["colors"])],
                    int(action["count"]),
                    (x_pos - 35.0, y_pos),
                    color_map,
                    radius=14.0,
                )
            )
            stimuli.append(
                stim_bank.get_and_format("count_label", count=int(action["count"]))
            )
            stimuli[-1].pos = [x_pos + 78.0, y_pos]
    return stimuli, targets, highlights


def _symbol_stimulus(stim_bank, spec: Mapping[str, Any], pos: tuple[float, float], size: float):
    shape = str(spec["shape"])
    fill = str(spec["color"])
    line = str(spec.get("line_color", "#263238"))
    if shape == "circle":
        return stim_bank.rebuild("symbol_circle", update_cache=False, radius=size / 2.0, pos=list(pos), fillColor=fill, lineColor=line)
    if shape == "square":
        return stim_bank.rebuild("symbol_square", update_cache=False, width=size, height=size, pos=list(pos), fillColor=fill, lineColor=line)
    if shape == "trapezoid":
        vertices = [[-0.52, -0.42], [0.52, -0.42], [0.34, 0.42], [-0.34, 0.42]]
        return stim_bank.rebuild("symbol_shape", update_cache=False, vertices=vertices, size=size, pos=list(pos), fillColor=fill, lineColor=line)
    edges = {"triangle": 3, "diamond": 4, "pentagon": 5}[shape]
    orientation = 45 if shape == "diamond" else 0
    return stim_bank.rebuild("symbol_polygon", update_cache=False, edges=edges, size=size, ori=orientation, pos=list(pos), fillColor=fill, lineColor=line)


def pattern_response_stimuli(stim_bank, settings: Any, trial: Mapping[str, Any]) -> tuple[list, dict[str, Any], dict[str, Any]]:
    condition_labels = _mapping(settings.generalization_labels)
    stimuli = [
        stim_bank.get("sample_header"),
        stim_bank.get_and_format("pattern_response_prompt", condition_label=str(condition_labels[str(trial["condition"])])),
        stim_bank.get("response_header"),
        stim_bank.get("choice_header"),
    ]

    sample_code = str(trial["sample_code"])
    sample_alphabet = _mapping(trial["sample_alphabet"])
    sample_x = _centers(len(sample_code), max_width=760.0, preferred_spacing=86.0)
    for x_pos, letter in zip(sample_x, sample_code):
        stimuli.append(_symbol_stimulus(stim_bank, _mapping(sample_alphabet[letter]), (x_pos, 235.0), 54.0))

    response_length = int(trial["response_length"])
    slot_x = _centers(response_length, max_width=980.0, preferred_spacing=72.0)
    slot_size = 58.0 if response_length <= 10 else 52.0
    for x_pos in slot_x:
        stimuli.append(stim_bank.rebuild("slot_template", update_cache=False, width=slot_size, height=slot_size, pos=[x_pos, 45]))

    alphabet = _mapping(trial["alphabet"])
    choice_x = _centers(len(alphabet), max_width=660.0, preferred_spacing=190.0)
    targets: dict[str, Any] = {}
    highlights: dict[str, Any] = {}
    for x_pos, letter in zip(choice_x, alphabet):
        tile = stim_bank.rebuild("symbol_choice_cell", update_cache=False, pos=[x_pos, -205])
        highlight = stim_bank.rebuild("symbol_choice_highlight", update_cache=False, pos=[x_pos, -205])
        targets[str(letter)] = tile
        highlights[str(letter)] = highlight
        stimuli.extend([tile, _symbol_stimulus(stim_bank, _mapping(alphabet[letter]), (x_pos, -205.0), 62.0)])
    return stimuli, targets, highlights


def edit_distance(observed: list[str], expected: list[str]) -> int:
    previous = list(range(len(expected) + 1))
    for row_index, observed_item in enumerate(observed, start=1):
        current = [row_index]
        for col_index, expected_item in enumerate(expected, start=1):
            current.append(
                min(
                    current[-1] + 1,
                    previous[col_index] + 1,
                    previous[col_index - 1] + (observed_item != expected_item),
                )
            )
        previous = current
    return previous[-1]


def score_sequence(selected: list[str], expected: list[str], offered: list[str]) -> dict[str, Any]:
    compared = min(len(selected), len(expected))
    matches = sum(selected[index] == expected[index] for index in range(compared))
    return {
        "exact_match": selected == expected,
        "position_accuracy": matches / len(expected) if expected else 0.0,
        "edit_distance": edit_distance(selected, expected),
        "used_all_symbols": set(offered).issubset(set(selected)),
    }


def summarize_session(rows: list[dict[str, Any]]) -> dict[str, Any]:
    action_rows = [row for row in rows if row.get("task_family") == "action"]
    pattern_rows = [row for row in rows if row.get("task_family") == "pattern"]

    def mean_accuracy(items: list[dict[str, Any]]) -> float:
        values = [float(item.get("position_accuracy", 0.0)) for item in items]
        return sum(values) / len(values) if values else 0.0

    return {
        "total_trials": len(rows),
        "action_trials": len(action_rows),
        "pattern_trials": len(pattern_rows),
        "action_position_accuracy": mean_accuracy(action_rows),
        "pattern_position_accuracy": mean_accuracy(pattern_rows),
        "exact_matches": sum(bool(row.get("exact_match")) for row in rows),
        "timeouts": sum(bool(row.get("timed_out")) for row in rows),
    }
