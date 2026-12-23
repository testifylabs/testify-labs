# Testify Labs

Asset hub for Testify Solutions. This repository holds the regression catalog for the public site, the Playwright suite that runs part of that catalog, and the workflows that run the suite.

## Quick start

Prerequisites: Node.js 20 or newer (use the Node.js LTS release), npm, and the Playwright browser binaries.

```bash
npm ci
npx playwright install --with-deps
npm test
```

The default environment is production (`.env.prod`). To run against staging:

```bash
TEST_ENV=staging npm run test:testify
```

Environment files (`.env.prod`, `.env.staging`) are gitignored; copy `.env.example` to create them locally.

## Repository map

| Path | Purpose |
| --- | --- |
| `prototype_mvp/tests/` | Main Playwright specs for Testify Solutions |
| `prototype_mvp/tests/pages/` | Page objects |
| `prototype_mvp/tests/helpers/` | URL and TestRail-style annotation helpers |
| `prototype_mvp/tests/fixtures/` | Stable test data |
| `prototype_mvp/portfolio/` | Legacy personal-portfolio specs, excluded from the default suite |
| `Complete_Test_Suite/` | CSV regression catalog and test-case source data |
| `Testify_Journal/` | Local Gemini journal generation and email delivery utilities |
| `docs/` | Maintainer guides and the generated field guide |
| `.github/workflows/` | Push/PR and scheduled regression pipelines |

## What a green build means

`npm test` runs the specs in `prototype_mvp/tests`. Those specs open paths on `BASE_URL`, so the host comes from the environment file. The default file is `.env.prod`, and the production site is [testifysolutions.net](https://testifysolutions.net).

`npm run test:testify` runs tests tagged `@testify` on Chromium only for fast local checks; `npm run test:testify:all` runs `@testify` across all five configured projects.

The older portfolio suite for artasheskocharyan.com lives in `prototype_mvp/portfolio`. It runs only through `npm run test:portfolio`.

## Catalog

`Complete_Test_Suite/` is the case library, TL-001 through TL-130, in the shape TestRail imports.

| Automation Type | Meaning |
| --- | --- |
| Automated | A Playwright test tagged with this id is in `prototype_mvp/tests` |
| Specified | The case is written down and has no spec yet |
| Manual | The case stays manual |

The automated ids today are TL-001 through TL-014, TL-029, TL-030, TL-032, and TL-050.

## Environments

`TEST_ENV` selects the env file. `prod` is the default and loads `.env.prod`. `staging` loads `.env.staging`.

```bash
TEST_ENV=staging npm run test:testify
```

Local `.env.prod` and `.env.staging` files are untracked and ignored by Git; use `.env.example` as the template.

## Commands

```bash
npm ci
npx playwright install --with-deps
npm test
npm run test:testify
npm run test:ui
npm run lint
npm run format:check
npm run allure:serve
```

`npm run format` writes Prettier changes. The change workflow runs `format:check`, which fails when a TypeScript file is out of style.

Reports: Playwright writes `playwright-report/`, and Allure writes `allure-results/`. Actions uploads both `playwright-report/` and `allure-results/` and keeps them for 30 days.

## Pipelines

`.github/workflows/playwright.yml` runs on a push or pull request to `main` or `master`. It audits high-severity npm findings, lints, checks formatting, runs `npm test` on five browser projects, and archives `playwright-report/` and `allure-results/`.

`.github/workflows/daily-regression.yml` runs at 07:00 UTC, and whenever someone starts it by hand. 07:00 UTC is midnight Pacific during daylight time, and 23:00 Pacific on the previous evening during standard time. The job installs all Playwright browsers, runs `npm run test:testify:all` across all five projects, and archives `playwright-report/` and `allure-results/`.

## Journal

`Testify_Journal/generate_daily_journal.sh` reads the last day's Gemini chat logs from `~/.gemini/tmp/testify-journal/chats` and writes `journal_YYYY-MM-DD.txt` into `Testify_Journal/`. The two send scripts in that directory mail the file. SMTP settings live in a `.env` next to the scripts. See `Testify_Journal/.env.example`.

## Maintainer documentation

- [Testing guide](docs/TESTING.md)
- [Contributing guide](docs/CONTRIBUTING.md)
- [Daily journal utilities](docs/JOURNAL.md)
- [Field guide PDF](docs/Testify-Labs-Field-Guide.pdf)
- [Agent instructions](AGENTS.md)
