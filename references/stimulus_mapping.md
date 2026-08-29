# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `sort` | `action_demo_step` | `action_demo_header`, `bin_outline`, `ball_template` | Four sequential displays of alternating single red/blue balls in opposite bins | `PITT2026` | Figure 2; Experiment 1 Methods Sort description | `psychopy_builtin` | `n/a` | Starting color and side are counterbalanced. |
| `sort` | `action_continue` | `action_response_prompt`, `action_cell`, `ball_template` | Visual action tiles for choosing a colored ball and left/right bin | `PITT2026` | Figure 2; continue the pattern without feedback | `psychopy_builtin` | `n/a` | Eight fixed digital selections. |
| `double` | `action_demo_step` | `action_demo_header`, `bin_outline`, `ball_template` | Alternating one-ball/two-ball color groups in opposite bins | `PITT2026` | Figure 2; Experiment 1 Methods Double description | `psychopy_builtin` | `n/a` | Color-number mapping is counterbalanced. |
| `double` | `action_continue` | `action_response_prompt`, `action_cell`, `ball_template`, `count_label` | Eight visual choices spanning color, quantity, and left/right bin | `PITT2026` | Figure 2; participants freely continued the demonstrated actions | `psychopy_builtin` | `n/a` | No rule name or correct response is shown. |
| `hitch` | `action_demo_step` | `action_demo_header`, `bin_outline`, `ball_template` | Red/blue ball accompanied by a black ball, alternating destination bins | `PITT2026` | Figure 2; Experiment 1 Methods Hitch description | `psychopy_builtin` | `n/a` | Black ball visually travels with each colored ball. |
| `hitch` | `action_continue` | `action_response_prompt`, `action_cell`, `ball_template` | Visual choices include paired colored+black ball groups and unpaired alternatives | `PITT2026` | Figure 2; Hitch response-feature analysis | `psychopy_builtin` | `n/a` | Alternatives permit observable hitch-rule errors. |
| `copy` | `pattern_response` | `sample_header`, `response_header`, `slot_template`, shape templates | Colored-shape sample row, identical response alphabet, same-length empty board | `PITT2026` | Figure 4; Experiment 2 Methods Copy condition | `psychopy_builtin` | `n/a` | First response is retained; no correctness feedback. |
| `translate` | `pattern_response` | `sample_header`, `response_header`, `slot_template`, shape templates | Same sample row with a completely different colored-shape response alphabet | `PITT2026` | Figure 4; Experiment 2 Methods Translate condition | `psychopy_builtin` | `n/a` | Includes cited black-circle/red-trapezoid exemplar. |
| `integrate` | `pattern_response` | `sample_header`, `response_header`, `slot_template`, shape templates | New response alphabet with one added symbol type and a longer response board | `PITT2026` | Figure 4; Experiment 2 Methods Integrate condition | `psychopy_builtin` | `n/a` | Every offered symbol should be used at least once. |
| `extend` | `pattern_response` | `sample_header`, `response_header`, `slot_template`, shape templates | Original sample remains visible; translated alphabet and 12 response slots | `PITT2026` | Figure 4; Experiment 2 Methods Extend condition | `psychopy_builtin` | `n/a` | Preserves abstract structure at a new length. |

All content is rendered with PsychoPy primitives; no external or placeholder assets are required.
