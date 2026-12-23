# Contributing

## Branch and change workflow

1. Create a focused branch from `main`.
2. Update or add the Playwright spec, page object, fixture, and CSV catalog entry as needed.
3. Run lint, formatting, and the smallest relevant test command locally.
4. Open a pull request to `main` or `master`.

Do not include real credentials, Cloudflare bypass tokens, Gmail app passwords, generated reports, or browser downloads in commits.

## Before opening a pull request

```bash
npm ci
npx playwright install --with-deps
npm run lint
npm run format:check
npm test
```

For Testify Solutions cases that can be limited to Chromium:

```bash
npm run test:testify
```

Use `npm run format` to apply repository TypeScript formatting.

## Adding an automated case

1. Confirm whether the case already exists in `Complete_Test_Suite/`.
2. Add or update the corresponding CSV row and keep the `TL-` ID stable.
3. Put the Playwright implementation in `prototype_mvp/tests/`.
4. Use a page object when locators are reused or represent a page-level API.
5. Tag the test with `@testify` and `@TL-xxx`.
6. Call `testifyCase('TL-xxx', 'Case title')`.
7. Assert user-visible behavior and fail for unexpected console errors when the case collects them.
8. Verify the case on its target project and environment.

## Automation conventions

- Prefer role and accessible-name locators first, then stable DOM attributes.
- Avoid arbitrary delays; use Playwright expectations and Playwright waits.
- Keep test setup in `beforeEach` only when it is shared by every test in the block.
- Use `siteURL()` for absolute URL assertions so `TEST_ENV` is respected.
- Keep the portfolio suite separate because it targets a different site.
- Treat live-site tests as integration tests: content, navigation, and third-party widgets may change outside this repository.

## CI expectations

The push/PR workflow performs:

1. npm dependency audit at `high` severity
2. ESLint
3. Prettier check
4. Playwright tests across all configured projects

The workflow uploads the Playwright HTML report even when tests fail.
