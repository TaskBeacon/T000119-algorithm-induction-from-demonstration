# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| `action_order` | `task.action_algorithms` | `sort, double, hitch` | `PITT2026` | Experiment 1 Methods: the three algorithms were presented in that order | `direct` | Fixed order is preserved. |
| `action_demo_steps` | `task.action_demo_steps` | `4` | `PITT2026` | Figure 2 caption and Experiment 1 Methods: four demonstrated steps/iterations | `direct` | Four visible action demonstrations precede response. |
| `action_response_window` | `timing.action_response_window_s` | `50.0 s` | `PITT2026` | Experiment 1 Methods: participants continued for 50 s | `direct` | No informative feedback. |
| `action_response_length` | `task.action_response_steps` | `8 action units` | `PITT2026` | Results report free responses of 4-32 balls (mean 20) | `inferred` | Fixed digital completion target gives two full cycles and supports framework-owned pointer capture. |
| `counterbalancing` | `task.overall_seed` + participant ID | starting color, color-side, and color-number assignment | `PITT2026` | Experiment 1 Methods states all assignments varied across participants | `adapted` | Deterministic participant-level counterbalancing. |
| `pattern_order` | `task.pattern_names` | `alternate, mirror4, hitch, mirror6, split, grow` | `PITT2026` | Experiment 2 Methods lists six patterns in this order | `direct` | All six used in human profile. |
| `sample_codes` | `task.pattern_bank.*.sample_code` | `ABAB; ABBA; ABCB; ABCCBA; AAABBB; ABBCCC` | `PITT2026` | Experiment 2 Methods | `direct` | Abstract codes are internal, never displayed. |
| `generalization_order` | `task.generalization_conditions` | `copy, translate, integrate, extend` | `PITT2026` | Experiment 2 Methods/Figure 4 | `direct` | Fixed within-pattern order. |
| `translate_length` | generated trial specs | same as sample | `PITT2026` | Translate uses a new response alphabet with the same board length | `direct` | Sample objects remain visible. |
| `integrate_length` | `task.pattern_bank.*.integrate_code` | 6, 6, 6, 8, 9, or 10 | `PITT2026` | Integrate lengthens boards from 4 to 6 and from 6 to 8/9/10 | `direct` | Adds one new symbol type. |
| `extend_length` | `task.extend_length` | `12` | `PITT2026` | Experiment 2 Methods: Extend boards contain 12 spaces | `direct` | Uses Translate alphabet. |
| `pattern_deadline` | `timing.pattern_response_window_s` | `60.0 s` | `PITT2026` | No Experiment 2 deadline reported | `inferred` | Conservative digital deadline; partial sequences are retained. |
| `demo_step_duration` | `timing.action_demo_step_s` | `1.0 s` | `PITT2026` | Live demonstration pacing not reported | `inferred` | QA/sim timing scaling applies without changing nominal metadata. |
| `iti_duration` | `timing.iti_s` | `0.5 s` | `PITT2026` | Inter-trial interval not reported | `inferred` | Neutral blank interval. |
| `condition_distribution` | `task.condition_weights` | `null` | `PITT2026` | Fixed task and condition order | `adapted` | A documented custom trial-spec generator preserves the published order. |

Decision type values: `direct`, `adapted`, `inferred`.

