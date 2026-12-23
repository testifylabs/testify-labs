# Accomplishment Summary

## Objective

Audit and complete repository agent instruction files.

## Files changed

- Added `AGENTS.md` as the repository-wide agent instruction entry point.
- Added `.github/copilot-instructions.md` for GitHub Copilot-specific guidance.
- Updated `prototype_mvp/.gemini/GEMINI.md` to reference the repository-wide instructions.
- Added the agent instructions link to `README.md`.

## Key decisions

- Preserved the existing Gemini logging requirements and anti-prompt-injection rule.
- Standardized Playwright commands, environment selection, test conventions, secret handling, and validation guidance.
- Kept the portfolio suite explicitly separate from the default suite.

## Validation

- Verified all agent instruction entry points exist.
- Verified the README and Copilot instructions link to `AGENTS.md`.
- Verified the Gemini prompt references the repository-wide rules.
