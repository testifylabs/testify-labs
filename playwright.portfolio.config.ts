import { defineConfig } from '@playwright/test';
import main from './playwright.config';

/**
 * The personal portfolio suite is kept out of the default test directory.
 * `npm test` covers testifysolutions.net. Run this file with `npm run test:portfolio`.
 */
export default defineConfig({
  ...main,
  testDir: './prototype_mvp/portfolio',
});
