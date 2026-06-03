# Contributing to X-CLP

X-CLP is an experimental protocol. Contributions should improve one of four dimensions:

1. `R_speed`: make review and reporting faster.
2. `S_structure`: improve protocol clarity and project structure.
3. `M_maintainability`: improve tests, docs, error handling, and configuration.
4. `E_evolvability`: make the protocol easier to extend into new languages, CI systems, and AEP-NEM workflows.

## Contribution Rules

- Keep functions small and readable.
- Do not add heavy dependencies without strong reason.
- Every new scoring rule should be documented in `spec/`.
- Every CLI behavior should have at least one example.
- Generated reports should be human-readable first, machine-readable second.

## Pull Request Checklist

- [ ] The code runs.
- [ ] The module boundaries are clear.
- [ ] The change has tests or a clear manual verification path.
- [ ] The documentation is updated.
- [ ] The change improves code life, not only short-term speed.
