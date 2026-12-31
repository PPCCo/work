// ILLUSTRATIVE Playwright e2e: critical journey + axe + keyboard-only path.
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test.describe('profile editing', () => {
  test.beforeEach(async ({ page }) => {
    // Use a seeded test user and a storage-state login fixture (global setup) — never real credentials.
    await page.goto('/app/profile');
  });

  test('user can update their display name', async ({ page }) => {
    await page.getByLabel('Display name').fill('Jordan Citizen');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByRole('status')).toContainText('Profile saved');
  });

  test('shows a field error for invalid input', async ({ page }) => {
    await page.getByLabel('Display name').fill('x');
    await page.getByRole('button', { name: 'Save' }).click();
    const input = page.getByLabel('Display name');
    await expect(input).toHaveAttribute('aria-invalid', 'true');
  });

  test('is operable with the keyboard only', async ({ page }) => {
    await page.getByLabel('Display name').focus();
    await page.keyboard.type('Keyboard User');
    await page.keyboard.press('Tab');
    await expect(page.getByRole('button', { name: 'Save' })).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('status')).toBeVisible();
  });

  test('has no serious or critical accessibility violations', async ({ page }) => {
    const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    const blocking = results.violations.filter((v) => ['serious', 'critical'].includes(v.impact ?? ''));
    expect(blocking, JSON.stringify(blocking.map((v) => v.id))).toEqual([]);
  });
});
