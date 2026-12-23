import { test, expect } from 'playwright/test';

for (const width of [1280, 390]) {
  test(`homepage and Art History reading paths work at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    const article = page.locator('article');

    await page.goto('/MAXIM/');
    await article.getByRole('link', { name: 'AI Engineering', exact: true }).click();
    await expect(page).toHaveURL(/\/MAXIM\/ai-engineering\/00-OVERVIEW\/$/);

    await page.goto('/MAXIM/');
    await article.getByRole('link', { name: 'Art History', exact: true }).click();
    await expect(page).toHaveURL(/\/MAXIM\/art-history\/00-OVERVIEW\/$/);
    await article.getByRole('link', { name: 'three art-history reading paths', exact: true }).click();
    await expect(page).toHaveURL(/\/MAXIM\/docs\/art-history-reading-paths\/$/);

    for (const name of ['discussion of handscrolls', 'geometric ornament', 'West African art']) {
      await article.getByRole('link', { name, exact: true }).click();
      await expect(page).toHaveURL(/\/MAXIM\/art-history\/10-NON-WESTERN\/#.+/);
      const anchor = decodeURIComponent(new URL(page.url()).hash.slice(1));
      await expect(article.locator(`[id="${anchor}"]`)).toBeVisible();
      await page.goBack();
    }
  });

  test(`guide directory and return link work at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    await page.goto('/MAXIM/');

    const desktopLink = page.locator('.md-tabs').getByRole('link', { name: 'Guides', exact: true });
    if (await desktopLink.isVisible()) {
      await desktopLink.click();
    } else {
      await page.locator('header label[for="__drawer"]').click();
      await page.locator('.md-nav--primary').getByRole('link', { name: 'Guides', exact: true }).click();
    }
    await expect(page).toHaveURL(/\/MAXIM\/guides\/$/);

    const article = page.locator('article');
    await article.getByRole('link', { name: 'All modules A–Z', exact: true }).click();
    await expect(page).toHaveURL(/\/MAXIM\/guides\/modules\/$/);
    await article.getByRole('link', { name: /^AI Engineering$/i }).click();
    await expect(page).toHaveURL(/\/MAXIM\/guides\/ai-engineering\/$/);
    await article.getByRole('link', { name: '04 · Agents', exact: true }).click();
    await expect(page).toHaveURL(/\/MAXIM\/ai-engineering\/04-AGENTS\/$/);

    await article.getByRole('link', { name: /^All guides in AI Engineering$/i }).click();
    await expect(page).toHaveURL(/\/MAXIM\/guides\/ai-engineering\/$/);
    await expect(article.getByRole('link', { name: '04 · Agents', exact: true })).toBeVisible();
  });
}
