# GitHub Copilot instructions

Follow [AGENTS.md](../AGENTS.md) for repository-wide agent behavior.

## Primary scope

- Preserve the existing TypeScript and Playwright conventions.
- Keep live-site assertions resilient to non-asserted content while remaining specific enough to detect regressions.
- Keep TestRail-style case IDs and tags synchronized with `Complete_Test_Suite/`.
- Use the existing `.env.prod` and `.env.staging` environment pattern.
- Use small, targeted test runs before broad browser suites.

## Validation

After code changes, run:

```bash
npm run lint
npm run format:check
npm test -- --project=chromium
```

Use `npm run test:testify` when validating automated Testify tags on Chromium.
