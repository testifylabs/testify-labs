import { test, expect } from '@playwright/test';
import data from './fixtures/homepage-data.json';
import { collectConsoleErrors } from './helpers/console-errors';
import { sitePathRegex, siteURL } from './helpers/site-url';
import { testifyCase } from './helpers/testify-case';
import { HomePage } from './pages/HomePage';

test.describe('Testify Solutions Homepage Regression', () => {
  let home: HomePage;

  test.beforeEach(async ({ page }) => {
    home = new HomePage(page);
    await home.goto();
  });

  test(
    'TL-001: Header Navigation - Logo Click',
    { tag: ['@testify', '@TL-001'] },
    async ({ page }) => {
      testifyCase('TL-001', 'Header Navigation - Logo Click');
      const consoleErrors = collectConsoleErrors(page);

      await page.goto(data.routes.about);
      await home.logoLink.click();

      await expect(page).toHaveURL(siteURL(data.routes.home));
      expect(consoleErrors, 'no console errors after logo click').toEqual([]);
    },
  );

  test(
    'TL-002: Header Navigation - Menu Links Functional',
    { tag: ['@testify', '@TL-002'] },
    async ({ page, context, isMobile }) => {
      test.skip(isMobile, 'Desktop header only; mobile navigation is covered by TL-004.');
      testifyCase('TL-002', 'Header Navigation - Menu Links Functional');

      // The header has no Home link; the logo returns to the homepage (TL-001).
      await home.navLink(data.navigation.aboutLink).click();
      await expect(page).toHaveURL(sitePathRegex(`${data.routes.about}?$`));

      await home.goto();
      await home.navLink(data.navigation.blogLink).click();
      await expect(page).toHaveURL(sitePathRegex(`${data.routes.blog}?$`));

      await home.goto();
      await home.navLink(data.navigation.contactLink).click();
      await expect(page).toHaveURL(sitePathRegex(`${data.routes.contact}?$`));

      await home.goto();
      await expect(home.talentLink).toHaveAttribute('target', '_blank');
      const [talentPage] = await Promise.all([
        context.waitForEvent('page'),
        home.talentLink.click(),
      ]);
      await expect(talentPage).toHaveURL(new RegExp(data.routes.talentExternalPattern, 'i'));
      await talentPage.close();

      await home.goto();
      await expect(page).toHaveURL(siteURL(data.routes.home));
    },
  );

  test(
    'TL-003: Header Navigation - Book a Demo Button',
    { tag: ['@testify', '@TL-003'] },
    async ({ page, isMobile }) => {
      test.skip(isMobile, 'Desktop header only; mobile navigation is covered by TL-004.');
      testifyCase('TL-003', 'Header Navigation - Book a Demo Button');

      await expect(home.headerCtaBtn).toBeVisible();
      await expect(home.headerCtaBtn).toHaveClass(/wp-element-button/);

      await home.headerCtaBtn.click();
      await expect(page).toHaveURL(sitePathRegex(`${data.routes.demo}?$`));
      await expect(
        page.getByRole('heading', { level: 1, name: new RegExp(data.demo.headingPattern, 'i') }),
      ).toBeVisible();
      await expect(home.headerCtaBtn).toBeVisible();
    },
  );

  test(
    'TL-004: Navigation - Mobile Responsiveness',
    { tag: ['@testify', '@TL-004'] },
    async ({ page }) => {
      testifyCase('TL-004', 'Navigation - Mobile Responsiveness');

      await page.setViewportSize({ width: 375, height: 667 });

      await expect(home.mobileMenuBtn).toBeVisible();
      await home.mobileMenuBtn.click();
      await expect(home.mobileNav.first()).toBeVisible();

      await home.mobileNavLink(data.navigation.aboutLink).click();
      await expect(page).toHaveURL(sitePathRegex(`${data.routes.about}?$`));

      await home.goto();
      await home.mobileMenuBtn.click();
      await expect(home.mobileCloseMenuBtn).toBeVisible();
      // The open menu overlay covers the header, so close it before using the logo.
      await home.mobileCloseMenuBtn.click();
      await expect(home.logoLink).toBeVisible();
      await home.logoLink.click();
      await expect(page).toHaveURL(siteURL(data.routes.home));
    },
  );

  test(
    'TL-005: Hero - Primary Value Proposition Display',
    { tag: ['@testify', '@TL-005'] },
    async () => {
      testifyCase('TL-005', 'Hero - Primary Value Proposition Display');

      await expect(home.heroEyebrow).toBeVisible();
      await expect(home.heroHeading).toHaveText(data.hero.heading);
      await expect(home.heroSubtext).toBeVisible();
      for (const highlightPattern of data.hero.highlights) {
        await expect(home.heroSection.getByText(new RegExp(highlightPattern, 'i'))).toBeVisible();
      }
    },
  );

  test('TL-006: Hero - Image Triptych Display', { tag: ['@testify', '@TL-006'] }, async () => {
    testifyCase('TL-006', 'Hero - Image Triptych Display');

    const sideImagePattern = new RegExp(data.hero.triptychSources.sidePattern, 'i');
    const centerImagePattern = new RegExp(data.hero.triptychSources.centerPattern, 'i');

    await expect(home.heroTriptychFirst).toBeVisible();
    await expect(home.heroTriptychCenter).toBeVisible();
    await expect(home.heroTriptychThird).toBeVisible();
    await expect(home.heroTriptychFirst).toHaveAttribute('src', sideImagePattern);
    await expect(home.heroTriptychCenter).toHaveAttribute('src', centerImagePattern);
    await expect(home.heroTriptychThird).toHaveAttribute('src', sideImagePattern);
  });

  test(
    'TL-007: Hero - CTA Buttons Functional',
    { tag: ['@testify', '@TL-007'] },
    async ({ page }) => {
      testifyCase('TL-007', 'Hero - CTA Buttons Functional');
      const consoleErrors = collectConsoleErrors(page);

      await expect(home.heroCtaBtn).toBeVisible();
      await expect(home.heroCtaBtn).toHaveClass(/wp-element-button/);
      await home.heroCtaBtn.hover();
      await home.heroCtaBtn.click();
      await expect(page).toHaveURL(sitePathRegex(data.routes.bookingPathPattern));
      expect(consoleErrors, 'no console errors after CTA click').toEqual([]);
    },
  );

  test('TL-008: Features - Three Column Layout', { tag: ['@testify', '@TL-008'] }, async () => {
    testifyCase('TL-008', 'Features - Three Column Layout');

    await home.featureOnDemandHeading.scrollIntoViewIfNeeded();
    await expect(home.featureOnDemandHeading).toBeVisible();

    await expect(home.featureSpeedText).toBeVisible();
    await expect(home.featureSpeedHeading).toBeVisible();
    await expect(
      home.page.getByText(new RegExp(data.features.speedDescriptionPattern, 'i')),
    ).toBeVisible();

    await expect(home.featureFlexibilityText).toBeVisible();
    await expect(home.featureFlexibilityHeading).toBeVisible();
    await expect(
      home.page.getByText(new RegExp(data.features.flexibilityDescriptionPattern, 'i')),
    ).toBeVisible();

    await expect(home.featureReliabilityText).toBeVisible();
    await expect(home.featureReliabilityHeading).toBeVisible();
    await expect(
      home.page.getByText(new RegExp(data.features.reliabilityDescriptionPattern, 'i')),
    ).toBeVisible();
  });

  test(
    'TL-009: Features - Responsive Behavior',
    { tag: ['@testify', '@TL-009'] },
    async ({ page }) => {
      testifyCase('TL-009', 'Features - Responsive Behavior');

      await page.setViewportSize({ width: 375, height: 812 });
      await home.goto();

      await home.featureSpeedHeading.scrollIntoViewIfNeeded();
      const speedBox = await home.featureSpeedHeading.boundingBox();
      const flexBox = await home.featureFlexibilityHeading.boundingBox();
      const relBox = await home.featureReliabilityHeading.boundingBox();

      expect(speedBox).not.toBeNull();
      expect(flexBox).not.toBeNull();
      expect(relBox).not.toBeNull();
      expect(flexBox!.y).toBeGreaterThan(speedBox!.y);
      expect(relBox!.y).toBeGreaterThan(flexBox!.y);

      const scrollWidth = await page.evaluate(() => document.documentElement.scrollWidth);
      const clientWidth = await page.evaluate(() => document.documentElement.clientWidth);
      expect(scrollWidth).toBeLessThanOrEqual(clientWidth + 1);
    },
  );

  const partnerLogosRemoved = {
    type: 'obsolete',
    description:
      'The partner logo section was removed in the October 2026 homepage redesign. ' +
      'Retire or rewrite this case in the catalog.',
  };

  test.fixme(
    'TL-010: Social Proof - Partner Logos Display',
    { tag: ['@testify', '@TL-010'], annotation: partnerLogosRemoved },
    async () => {},
  );

  test.fixme(
    'TL-011: Social Proof - Logo Links',
    { tag: ['@testify', '@TL-011'], annotation: partnerLogosRemoved },
    async () => {},
  );

  test('TL-012: Closing CTA - Content Display', { tag: ['@testify', '@TL-012'] }, async () => {
    testifyCase('TL-012', 'Closing CTA - Content Display');

    await home.ctaHeading.scrollIntoViewIfNeeded();
    await expect(home.ctaHeading).toBeVisible();
    for (const callout of data.cta.callouts) {
      await expect(home.ctaSection.getByText(callout)).toBeVisible();
    }
  });

  test(
    'TL-013: Closing CTA - Schedule a Demo Button',
    { tag: ['@testify', '@TL-013'] },
    async ({ page }) => {
      testifyCase('TL-013', 'Closing CTA - Schedule a Demo Button');

      await home.scheduleDemoBtn.scrollIntoViewIfNeeded();
      await expect(home.scheduleDemoBtn).toBeVisible();
      await home.scheduleDemoBtn.hover();
      await home.scheduleDemoBtn.click();

      await expect(page).toHaveURL(sitePathRegex(data.routes.bookingPathPattern));
      await expect(home.bookingAnchor).toBeVisible({ timeout: 15_000 });
    },
  );

  test('TL-014: FAQ - Accordion Functionality', { tag: ['@testify', '@TL-014'] }, async () => {
    testifyCase('TL-014', 'FAQ - Accordion Functionality');

    await home.faqSection.scrollIntoViewIfNeeded();
    await expect(home.faqHeading).toBeVisible();
    await expect(home.faqQuestions).toHaveCount(data.faq.expectedCount);

    if ((await home.faqAccordionItems.count()) > 0) {
      const first = home.faqAccordionItems.first();
      await first.locator('summary').click();
      await expect(first).toHaveAttribute('open', '');
      await home.faqAccordionItems.nth(1).locator('summary').click();
      await first.locator('summary').click();
      await expect(first).not.toHaveAttribute('open', '');
    } else {
      // Site uses static FAQ columns; answers are visible without expand/collapse.
      await expect(home.faqQuestions.nth(0)).toContainText(
        new RegExp(data.faq.firstQuestionPattern, 'i'),
      );
      await expect(
        home.faqSection.getByText(new RegExp(data.faq.firstAnswerPattern, 'i')),
      ).toBeVisible();
      await expect(home.faqQuestions.nth(1)).toContainText(
        new RegExp(data.faq.secondQuestionPattern, 'i'),
      );
      await expect(
        home.faqSection.getByText(new RegExp(data.faq.secondAnswerPattern, 'i')),
      ).toBeVisible();
    }
  });
});
