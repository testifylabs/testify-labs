import { Page, Locator } from '@playwright/test';
import data from '../fixtures/homepage-data.json';

export class HomePage {
  readonly page: Page;
  readonly nav: Locator;
  readonly logoLink: Locator;
  readonly talentLink: Locator;
  readonly headerCtaBtn: Locator;
  readonly mobileMenuBtn: Locator;
  readonly mobileCloseMenuBtn: Locator;
  readonly mobileNav: Locator;

  readonly heroSection: Locator;
  readonly heroEyebrow: Locator;
  readonly heroHeading: Locator;
  readonly heroSubtext: Locator;
  readonly heroCtaBtn: Locator;
  readonly heroTriptychFirst: Locator;
  readonly heroTriptychCenter: Locator;
  readonly heroTriptychThird: Locator;

  readonly featureOnDemandHeading: Locator;
  readonly featureSpeedText: Locator;
  readonly featureSpeedHeading: Locator;
  readonly featureFlexibilityText: Locator;
  readonly featureFlexibilityHeading: Locator;
  readonly featureReliabilityText: Locator;
  readonly featureReliabilityHeading: Locator;

  readonly ctaHeading: Locator;
  readonly ctaSection: Locator;
  readonly scheduleDemoBtn: Locator;
  readonly bookingAnchor: Locator;

  readonly faqSection: Locator;
  readonly faqHeading: Locator;
  readonly faqQuestions: Locator;
  readonly faqAccordionItems: Locator;

  constructor(page: Page) {
    this.page = page;

    const banner = page.getByRole('banner');
    this.nav = banner.getByRole('navigation', { name: data.navigation.navName, exact: true });
    this.logoLink = banner.getByRole('link', { name: data.navigation.logoName, exact: true });
    this.talentLink = this.nav.getByRole('link', { name: data.navigation.talentLink });
    this.headerCtaBtn = banner.getByRole('link', {
      name: data.navigation.headerCtaButton,
      exact: true,
    });
    this.mobileMenuBtn = page.getByRole('button', { name: data.navigation.mobileMenuButton });
    this.mobileCloseMenuBtn = page.getByRole('button', {
      name: data.navigation.mobileCloseMenuButton,
    });
    this.mobileNav = page.locator(
      '#modal-2-content, .wp-block-navigation__responsive-container-content',
    );

    this.heroSection = page.locator(data.hero.sectionSelector);
    this.heroEyebrow = this.heroSection.getByText(data.hero.eyebrow, { exact: true });
    this.heroHeading = page.getByRole('heading', { level: 1 });
    this.heroSubtext = this.heroSection.getByText(data.hero.subtext, { exact: false });
    this.heroCtaBtn = this.heroSection.getByRole('link', { name: data.hero.ctaButton });

    const triptychAll = this.heroSection.locator('figure img');
    this.heroTriptychFirst = triptychAll.nth(0);
    this.heroTriptychCenter = triptychAll.nth(1);
    this.heroTriptychThird = triptychAll.nth(2);

    this.featureOnDemandHeading = page.getByRole('heading', {
      name: new RegExp(data.features.heading, 'i'),
    });
    this.featureSpeedText = page.getByText(data.features.speed, { exact: true });
    this.featureSpeedHeading = page.getByRole('heading', {
      name: data.features.speedHeading,
    });
    this.featureFlexibilityText = page.getByText(data.features.flexibility, { exact: true });
    this.featureFlexibilityHeading = page.getByRole('heading', {
      name: new RegExp(data.features.flexibilityHeadingPattern, 'i'),
    });
    this.featureReliabilityText = page.getByText(data.features.reliability, { exact: true });
    this.featureReliabilityHeading = page.getByRole('heading', {
      name: new RegExp(data.features.reliabilityHeadingPattern, 'i'),
    });

    this.ctaHeading = page.getByRole('heading', { name: data.cta.heading });
    this.ctaSection = page.locator(data.cta.sectionSelector).filter({ has: this.ctaHeading });
    this.scheduleDemoBtn = this.ctaSection.getByRole('link', {
      name: data.cta.scheduleDemoButton,
    });
    this.bookingAnchor = page.locator(data.cta.bookingAnchorSelector).first();

    this.faqSection = page.locator(data.faq.sectionSelector);
    this.faqHeading = this.faqSection.getByRole('heading', {
      name: data.faq.heading,
      level: 2,
    });
    this.faqQuestions = this.faqSection.getByRole('heading', { level: 3 });
    this.faqAccordionItems = this.faqSection.locator('details');
  }

  navLink(name: string): Locator {
    return this.nav.getByRole('link', { name });
  }

  mobileNavLink(name: string): Locator {
    return this.mobileNav.getByRole('link', { name });
  }

  async goto() {
    await this.page.goto(data.routes.home);
  }
}
