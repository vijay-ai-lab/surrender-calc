# Agent instructions

This file is guidance. The real controls are enforced elsewhere (permissions, protected paths,
required checks), so following this file keeps your PRs from being rejected; it does not grant access.

## Stack
Python 3.12, src layout (`src/app_core`), pytest, ruff. Synthetic data only.

## Commands
- `make verify` runs lint, format check, tests and the coverage gate. Run it before every push.

## Order of work
1. A person writes `docs/intent.md`.
2. Draft `docs/requirements.md` from the intent. A person reviews and merges it.
3. Draft `docs/design.md` from the requirements. A person reviews and merges it.
4. Draft `docs/tasks.md` from the design. A person reviews and merges it, then creates the issues.
5. Build one issue at a time.

Do one step per intent issue. A step that only writes documents needs no tests.

## Document formats
Requirements, one per line, numbered and never renumbered:

    - REQ-001: The system shall ...

Tasks, one block each:

    ## Task: Short title
    Requirements: REQ-001, REQ-002
    Problem: One line on what and why.
    Risk: Low
    Data: Synthetic only
    Out of scope: What must not change.
    Criteria:
    - Given ..., when ..., then ...

`Risk` is Low or High. High means it changes calculation or financial logic.

## Rules
- Work only from a linked intent issue. Criterion k of issue N needs a test function named `test_acN_k_*`.
- Keep PRs under 400 changed lines and focused on the issue.
- Do not edit protected paths: everything listed in `.github/CODEOWNERS` except `docs/` and new test files.
- Use only packages on the allowlist in `policy/policy.toml`. If you need another, say so and stop.
- No network calls, no secrets, no real data.
- Never claim tests passed. CI decides.
