import { Page, Locator } from '@playwright/test';
import data from '../fixtures/contact-data.json';

export class ContactPage {
  readonly page: Page;
  readonly heading: Locator;
  readonly form: Locator;
  readonly nameInput: Locator;
  readonly emailInput: Locator;
  readonly submitBtn: Locator;
  readonly bookingWidget: Locator;

  constructor(page: Page) {
    this.page = page;
    this.heading = page.getByRole('heading', { name: new RegExp(data.headingPattern, 'i') });
    this.form = page
      .locator('form')
      .filter({ hasText: new RegExp(data.form.filterPattern, 'i') })
      .first();
    this.nameInput = this.form
      .getByRole('textbox', { name: new RegExp(data.form.nameLabelPattern, 'i') })
      .or(this.form.locator(data.form.nameInputSelector));
    this.emailInput = this.form
      .getByRole('textbox', { name: new RegExp(data.form.emailLabelPattern, 'i') })
      .or(this.form.locator(data.form.emailInputSelector));
    this.submitBtn = this.form
      .getByRole('button', { name: new RegExp(data.form.submitLabelPattern, 'i') })
      .or(this.form.locator(data.form.submitInputSelector));
    this.bookingWidget = page.locator(data.booking.widgetSelector).first();
  }

  async goto() {
    await this.page.goto(data.routes.contact, { waitUntil: 'domcontentloaded' });
  }

  async gotoBooking() {
    await this.page.goto(data.routes.booking, { waitUntil: 'domcontentloaded' });
  }
}
