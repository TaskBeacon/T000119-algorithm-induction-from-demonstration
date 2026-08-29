# Task Plot Review

Final status: PASS after five ImageGen rounds plus deterministic slot-count normalization.

- Round 1: overall five-row layout passed; Ball action numbering skipped 6 and Copy lacked visible choices.
- Round 2: Copy choices were repaired; Ball continuation still contained only seven slots.
- Round 3: Ball continuation became an exact 2-by-4 grid and Copy became an exact six-slot board; the enlarged Ball panel entered the header-safe band.
- Round 4: Ball panel alignment was repaired; the blank header band remained too shallow for the fixed title/subtitle lockup.
- Round 5: all timeline content was moved below the header-safe band and retained correct labels and timings. ImageGen duplicated the Extend board to fourteen slots.
- Post-generation normalization: `normalize_task_flow_slots.ps1` redrew only the Extend slot strip as the canonical twelve-position board. No semantic content or layout outside that strip changed.

Final visual audit:

- Exactly five rows in canonical order: Ball actions, Copy, Translate, Integrate, Extend.
- Ball continuation contains eight response slots and eight action choices.
- Copy contains six response slots with the three source-alphabet choices.
- Translate contains six slots with the three transfer-alphabet choices.
- Integrate contains eight slots with four choices, including the added purple symbol.
- Extend contains exactly twelve slots with the three transfer-alphabet choices.
- All phase labels and timings match the canonical configuration.
- Title, construct subtitle, and TaskBeacon logo fit entirely within the header band.
- No overlaps, clipped text, people, devices, invented feedback, or incorrect stimulus families remain.
