# Task Logic Audit

This audit was extracted from Pitt et al. (2026), especially Results and Methods for Experiments 1 and 2 and Figures 2 and 4. It predates the task implementation and does not derive protocol facts from code.

## 1. Paradigm Intent

- Task: Algorithm Induction from Demonstration
- Primary construct: program induction from sparse demonstrations and transfer of abstract sequential structure.
- Manipulated factors: action algorithm (`sort`, `double`, `hitch`); shape-pattern rule (`alternate`, `mirror4`, `hitch`, `mirror6`, `split`, `grow`); generalization demand (`copy`, `translate`, `integrate`, `extend`).
- Dependent measures: ordered response sequence, exact-match status, position-wise accuracy, completion latency, timeout, and whether all offered symbol types were used.
- Key citations: Pitt et al. (2026), Experiment 1 Methods (four demonstrations, 50 s continuation, no informative feedback) and Experiment 2 Methods/Figure 4 (six sample patterns and Copy/Translate/Integrate/Extend conditions).

The published experiments were conducted with tabletop balls, bins, printed cards, blocks, and response boards. This implementation is a screen-based behavioral adaptation: visible objects, order, response alphabets, and no-feedback logic are preserved; a click on a composite action tile replaces physically moving a ball group into a bin.

## 2. Block/Trial Workflow

### Block Structure

- Total blocks: 2.
- Block 1, action sequences: three trials in the fixed published order Sort, Double, Hitch.
- Block 2, pattern generalization: six sample patterns in the published order Alternate, Mirror.4, Hitch, Mirror.6, Split, Grow; each receives Copy, Translate, Integrate, and Extend in that fixed order (24 trials).
- Trials per block: 3 and 24 in the human profile; QA/simulation profiles use all three action algorithms and a two-pattern subset with all four generalization conditions.
- Randomization/counterbalancing: Experiment 1 starting color, color-to-side assignment, and (for Double) color-to-number assignment vary deterministically with participant ID. Experiment 2 preserves the paper's fixed task order.
- Condition weight policy: not applicable; `task.condition_weights` is null.
- Condition generation method: custom `build_trial_blocks(...)` in `src/utils.py`. Simple labels are insufficient because the published design requires fixed cross-condition order, pattern-specific response lengths, concrete alphabets, and precompiled expected sequences. Each condition passed to `run_trial.py` is a hashable `TrialSpec` whose preplanned payload contains `task_family`, `condition`, `pattern_name`, `sample_code`, `response_code`, `alphabet`, `response_length`, and `expected_response` as applicable.
- Runtime-generated trial values: none. Counterbalancing and every expected sequence are preplanned before `BlockUnit.run_trial(...)` from `overall_seed` plus participant identity.

### Trial State Machine

Action-sequence trial:

1. `action_demo_step` (repeated four times)
   - Onset trigger: `action_demo_onset`.
   - Stimuli shown: two side-by-side response bins and the currently demonstrated colored ball group in its destination bin; step counter at the top.
   - Valid keys: none.
   - Timeout behavior: advances after the configured digital display duration.
   - Next state: next demo step, then `action_continue`.
2. `action_continue`
   - Onset trigger: `action_response_onset`.
   - Stimuli shown: compact four-step demonstration strip, labeled left/right bin columns, and visual action tiles containing one/two balls or color pairs.
   - Valid responses: pointer/touch selection of action tiles.
   - Timeout behavior: ends after 50 s and records the partial sequence without feedback.
   - Next state: `trial_iti`.
3. `trial_iti`
   - Onset trigger: `trial_iti`.
   - Stimuli shown: blank field.
   - Valid keys: none.
   - Timeout behavior: fixed-duration advance.
   - Next state: next trial.

Pattern-generalization trial:

1. `pattern_response`
   - Onset trigger: `pattern_response_onset`.
   - Stimuli shown: persistent sample row, fixed-length empty response board, and the available response alphabet as colored geometric symbols.
   - Valid responses: pointer/touch selection of response symbols, one per board position.
   - Timeout behavior: ends after the configured 60 s digital deadline and records a partial response.
   - Next state: `trial_iti`.
2. `trial_iti`
   - Onset trigger: `trial_iti`.
   - Stimuli shown: blank field.
   - Valid keys: none.
   - Timeout behavior: fixed-duration advance.
   - Next state: next trial.

No response-contingent feedback is shown in either block.

## 3. Condition Semantics

- `sort`: alternating single red/blue balls placed into opposite bins; the starting color and color-side mapping are counterbalanced.
- `double`: alternating colors, bins, and group sizes one/two; starting color, color-side, and color-number mappings are counterbalanced.
- `hitch`: the Sort structure with a black ball accompanying each red or blue ball group.
- `copy`: reproduce the sample sequence with the same colored-shape alphabet and the same length.
- `translate`: preserve the abstract sequence and length using an entirely new colored-shape alphabet.
- `integrate`: use an alphabet containing one additional unfamiliar symbol and a longer board; the canonical scoring sequence incorporates every offered symbol at least once.
- `extend`: preserve the sample's structure on a 12-position board using the translated alphabet.

The six sample codes are `ABAB`, `ABBA`, `ABCB`, `ABCCBA`, `AAABBB`, and `ABBCCC`, directly matching Experiment 2 Methods. Participant-facing words, headings, and option labels are defined in config stimuli. Concrete shape construction uses config-defined templates plus task-specific geometry helpers so localization does not require code edits.

## 4. Response and Scoring Rules

- Response mapping: pointer/touch clicks on visible action tiles or response-symbol tiles.
- Response key source: target names are derived from the preplanned condition; `StimUnit.capture_pointer_sequence(...)` owns hit testing and ordered response capture.
- Missing-response policy: partial responses are retained; `timed_out=true` when the required fixed digital response length is not completed.
- Correctness logic: exact ordered match plus position-wise accuracy against a condition-specific canonical sequence. For Integrate, `used_all_symbols` is also recorded.
- Reward/penalty updates: none.
- Running metrics: session summary includes action accuracy, pattern accuracy, exact matches, and timeouts; it is saved after the run and is not shown as informative trial feedback.

## 5. Stimulus Layout Plan

- Action demonstration: heading at `[0, 320]`; left/right bin outlines centered at `[-260, -40]` and `[260, -40]`, each 360 × 330 px; bin labels at y = 145; ball groups centered inside the destination bin with at least 44 px center-to-center spacing.
- Action continuation: four compact demo tokens across y = 245; left/right column headings at x = -280/+280, y = 125; action-tile hitboxes in two explicit columns and up to four rows between y = 50 and -235. Tiles are 240 × 58 px with colored balls and short count labels.
- Pattern response: sample row centered at y = 245 with 72 px item spacing; empty board centered at y = 55 with 62 px slots (reduced spacing for 12 items); choice tiles centered at y = -190 with 150 px spacing. Headings occupy distinct y anchors and never share the item rows.
- Readability/overlap checks: 1280 × 800 px canonical window, 26-34 px SimHei text, high-contrast outlines, and QA screenshots/flow-art inspection before release.
- Rationale: the layout preserves the tabletop paper-card/response-board hierarchy while supporting pointer input.

## 6. Trigger Plan

- `experiment_start` 1; `block_start` 10; `action_demo_onset` 20; `action_response_onset` 30; `pointer_select` 31; `response_complete` 32; `response_timeout` 33; `pattern_response_onset` 40; `trial_iti` 50; `block_end` 90; `experiment_end` 99.

## 7. Architecture Decisions (Auditability)

- `main.py` runtime flow style: one explicit mode-aware flow with two visibly separate blocks.
- `utils.py` used: yes, only for published sequence preplanning, counterbalancing, task-specific stimulus composition, and scoring.
- Custom controller used: no.
- Custom generator: yes, because fixed order and pattern-specific item-level plans cannot be represented by evenly generated labels alone.
- Legacy/backward-compatibility fallback logic required: no.
- Infrastructure ownership: trial IDs, pointer hit testing, timing scaling, simulation injection, response/timeout triggers, and phase persistence remain in PsyFlow public APIs.

## 8. Inference Log

- Digital action response length: fixed at eight action units. The paper allowed free responding for 50 s (4-32 balls observed), but `capture_pointer_sequence` requires an auditable fixed completion target; eight units provide two complete cycles for each rule.
- Digital demonstration duration: 1.0 s per shown step because the live experimenter pacing was not reported.
- Pattern response deadline: 60 s because Experiment 2 did not report a time limit; the value is conservative and does not alter order or response semantics.
- Dynamic response-board filling: selections highlight at the choice row but empty slots do not fill during capture; the ordered selection list is still stored exactly. This uses PsyFlow's standard pointer-sequence primitive without a task-local drawing loop.
- Copy repetition/comprehension gating: the digital baseline records the first copy attempt and does not repeat it, avoiding informative correction and keeping a fixed auditable schedule. The original experiment repeated failed Copy/Translate attempts, while analyzing initial responses.
- Exact translated/integrated symbol colors and shapes: the article gives examples rather than a complete item-by-item assignment; the implementation uses the cited examples (green triangle, blue diamond, orange square; black circle, red trapezoid) and a clearly distinct purple pentagon for the added alphabet item.
- Canonical Integrate/Extend targets: deterministic rule-consistent targets are used for online descriptive scoring; the raw ordered response remains primary because the paper's analysis allowed multiple target-equivalent patterns.
