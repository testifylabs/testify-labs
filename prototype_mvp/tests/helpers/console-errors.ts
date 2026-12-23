import type { Page } from '@playwright/test';

// Third-party 403 noise, and errors from Playwright's own Firefox driver (juggler), not the site.
const IGNORED_CONSOLE_ERROR_PATTERN = /Failed to load resource.*403|chrome:\/\/juggler\//i;

/** Captures browser console errors while ignoring known noise that does not come from the site. */
export function collectConsoleErrors(page: Page): string[] {
  const consoleErrors: string[] = [];
  page.on('console', (msg) => {
    if (msg.type() === 'error' && !IGNORED_CONSOLE_ERROR_PATTERN.test(msg.text())) {
      consoleErrors.push(msg.text());
    }
  });
  return consoleErrors;
}
