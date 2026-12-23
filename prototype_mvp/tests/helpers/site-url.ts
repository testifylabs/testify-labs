import { test } from '@playwright/test';

const FALLBACK_ORIGIN = 'https://testifysolutions.net';

function escapeRegExp(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** Origin from the active project's baseURL, without a trailing slash. */
export function siteOrigin(): string {
  const configured = test.info().project.use.baseURL || FALLBACK_ORIGIN;
  return configured.replace(/\/$/, '');
}

/** Absolute URL for a path on the site selected by TEST_ENV. */
export function siteURL(pathname = '/'): string {
  const origin = siteOrigin();
  if (pathname === '' || pathname === '/') {
    return `${origin}/`;
  }
  const path = pathname.startsWith('/') ? pathname : `/${pathname}`;
  return `${origin}${path}`;
}

/** Regex matching a path pattern anchored to the active TEST_ENV origin. */
export function sitePathRegex(pathPattern: string): RegExp {
  const normalized = pathPattern.startsWith('/') ? pathPattern : `/${pathPattern}`;
  return new RegExp(`^${escapeRegExp(siteOrigin())}${normalized}`);
}
