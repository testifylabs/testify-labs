# Daily regression failure: investigation and fix

## Objective

Find out why the scheduled "Daily Regression Run" workflow kept failing, and make the `@testify` suite pass against the live site again.

## Findings

- The workflow never passed. Runs from June 12–30, 2026 were cancelled, runs from July 1 to August 11 failed, and GitHub then disabled the schedule for inactivity (`disabled_inactivity`). Logs and artifacts for those runs have expired.
- The live homepage was redesigned in October 2026. Navigation, hero, CTA, partner logo and FAQ content no longer matched the tests.
- The Cloudflare bypass header was set through `extraHTTPHeaders`, so it went to third-party origins too. Their CORS preflights failed (for example the Cloudflare Insights beacon), and the console-error checks in TL-001 and TL-007 failed with them.
- The `CF_BYPASS_TOKEN` value committed in `d3ec34b` is placeholder text, not a secret, and no Cloudflare rule on the zone checks the header. There is nothing to rotate. (An earlier version of this log said otherwise.)

## Files changed

- `playwright.config.ts`, both workflows in `.github/workflows/`, `.env.example` and the local env files: removed the bypass header and `CF_BYPASS_TOKEN`.
- `AGENTS.md`, `docs/TESTING.md`, `docs/build_field_guide.py`: removed the token instructions.
- `prototype_mvp/tests/helpers/console-errors.ts`: ignore errors from Playwright's Firefox driver (`chrome://juggler/`).
- `prototype_mvp/tests/pages/HomePage.ts`, `prototype_mvp/tests/fixtures/homepage-data.json`: selectors and data for the redesigned homepage.
- `prototype_mvp/tests/initial_regression.spec.ts`, `prototype_mvp/tests/20260610_231700_testifysolutions_net_contact_regression.spec.ts`: homepage cases updated for the redesign. The contact spec has no net change from this work.
- `Complete_Test_Suite/Testify_Labs_Homepage_Regression_Tests.csv`: TL-002, TL-003, TL-005 to TL-008, TL-012 and TL-013 updated to match the current site. IDs are unchanged.
- `prototype_mvp/features/initial_regression_suite.feature`, `README.md`: documentation updated to match.
- `package-lock.json`: compatible updates that clear one critical and one high npm advisory, which failed the CI audit step.

## Key decisions

- TL-003 now covers the header "Book a demo" button, which goes to `/demo/`. `/marketplace/` now redirects to `/demo/`.
- TL-012 and TL-013 now cover the closing "Experience Quality by Testify Today" CTA, which replaced the marketplace CTA.
- TL-007 uses the new hero "Schedule a Demo" button.
- TL-010 and TL-011 (partner logos) are parked with `test.fixme` and an `obsolete` annotation, because that section no longer exists. Their catalog rows are unchanged until someone decides whether to retire or rewrite them.
- TL-002 and TL-003 are skipped on the mobile projects because they cover the desktop header. TL-004 covers mobile navigation.
- TL-004 now closes the mobile menu before clicking the logo, because the open overlay covers the header.
- Both workflows are pinned to `ubuntu-24.04`, because Playwright 1.58.2 does not support Ubuntu 26.04, which `ubuntu-latest` now uses.

## Validation

- Reproduced the failure from `d3ec34b` in a temporary worktree: 12 failed, 4 passed and 2 skipped on chromium.
- After the fix and with the token removed (December 22), `npm run test:testify:all` on all five projects with `CI=1 CI_WORKERS=2`: 76 passed, 14 skipped and 0 failed.
- `npm run lint`: 0 errors. The new warnings are the intentional skip and fixme cases.
- `npm run format:check`: passes.

## Remaining work

- Rebuild `docs/Testify-Labs-Field-Guide.pdf` from `docs/build_field_guide.py`. The PDF still describes the bypass token, and `reportlab` is not installed on this machine.
- Commit the working tree, then turn the schedule back on with `gh workflow enable daily-regression.yml`.
- Decide whether to retire TL-010 and TL-011 or rewrite them for the new "closed beta" section.
- The FAQ is now static, so TL-014's accordion branch never runs. Consider rewriting the case without conditional expectations.
