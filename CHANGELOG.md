# CHANGELOG

## [0.1.0] - 2026-08-29

### Added

- Implemented Pitt et al. (2026) Experiment 1 action algorithms: Sort, Double, and Hitch.
- Implemented Experiment 2 sample structures and Copy, Translate, Integrate, and Extend transfer conditions.
- Added deterministic participant-level action counterbalancing, pointer-sequence response capture, sequence scoring, and one-row-per-logical-trial outputs.
- Added Chinese participant-facing configuration, TAPS v0.2.0 metadata, evidence mappings, paradigm audit, QA profile, scripted simulation, sampler simulation, and task logic tests.

### Changed

- Adapted the physical tabletop response to visual pointer-selection tiles while preserving ordered action and symbol semantics.
- Standardized the digital continuation length and documented inferred digital timing choices.

### Fixed

- Ensured block condition specifications are hashable and export semantic condition labels.
