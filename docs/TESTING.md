# Testing guide

## Prerequisites

- Node.js 20+ and npm
- Playwright browsers: `npx playwright install --with-deps`
- Network access to the selected Testify Solutions environment

## Environment selection

`playwright.config.ts` loads `.env.<TEST_ENV>`; `TEST_ENV` defaults to `prod`.

| Environment | File | Default URL |
| --- | --- | --- |
| Production | `.env.prod` | `https://testifysolutions.net` |
| Staging | `.env.staging` | `https://staging.testifysolutions.net` |

Use the environment by prefixing a command:

```bash
TEST_ENV=prod npm run test:testify
TEST_ENV=staging npm run test:testify
```

Set `BASE_URL` in the selected file. Do not commit real secrets.

## Test commands

```bash
npm test                                      # Every spec in prototype_mvp/tests
npm run test:testify                          # @testify cases on Chromium
npm run test:testify:all                      # @testify cases across all 5 projects
npm run test:testify -- --grep @TL-013        # One or more tagged cases
npm run test:headed:testify                   # Nightly suite in headed Chromium
npm run test:ui                               # Playwright UI mode
npm run test:report                           # Open the HTML report
npm run test:portfolio                        # Personal portfolio suite
npm run lint
npm run format:check
```

## Projects and browsers

The default configuration runs five Playwright projects: Chromium, Firefox, WebKit, Mobile Chrome (Pixel 5), and Mobile Safari (iPhone 12).

CI sets up two workers by default and retries failures twice. Set `CI_WORKERS` to change the worker count; Playwright caps the value from 1 to 4.

The `@testify` quick local command runs against Chromium (`npm run test:testify`), while `npm run test:testify:all` and the nightly CI workflow run `@testify` across all five projects.

## Test organization

- Specs live in `prototype_mvp/tests/*.spec.ts`.
- Reusable locators belong in a page object under `prototype_mvp/tests/pages/`.
- Shared URL behavior belongs in `prototype_mvp/tests/helpers/`.
- Stable copy or fixture values belong in `prototype_mvp/tests/fixtures/`.
- Feature files under `prototype_mvp/features/` document scenarios but are not execution drivers.
- The `prototype_mvp/portfolio/` suite is separate and is not included by `npm test`.

Use `testifyCase()` for new automated cases so each test has both a case-ID annotation and a TestRail-style `testrail` annotation:

```ts
testifyCase('TL-xxx', 'Case title');
```

Add tags in the test options, for example `{ tag: ['@testify', '@TL-xxx'] }`.

## Reports

- `playwright-report/` contains the HTML Playwright report.
- `allure-results/` contains Allure raw results.
- `allure-report/` is generated output and is ignored by Git.

Useful Allure commands:

```bash
npm run allure:generate
npm run allure:serve
```

GitHub Actions uploads both `playwright-report/` and `allure-results/` on success and failure with a 30-day retention period.

## Troubleshooting

- **Wrong site is being tested:** verify `TEST_ENV`, `BASE_URL`, and shell environment precedence.
- **A route is rejected by Cloudflare:** look up the request in the zone's **Security > Events** to see which rule blocked it.
- **Browser binary missing:** rerun `npx playwright install --with-deps`.
- **Selectors pass locally but fail in CI:** use `npm test -- --project=chromium` and compare viewport-specific behavior.
