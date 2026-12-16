import { test, expect } from 'playwright/test';

for (const width of [1280, 390]) {
  test(`citation and footnote keyboard links work at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    await page.goto('/MAXIM/docs/citations/');

    const reference = page.locator('#cite-ref-ongaro2014raft');
    const citation = page.locator('#cite-call-1 a');
    await citation.focus();
    await expect(citation).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(/#cite-ref-ongaro2014raft$/);
    await expect(reference.getByRole('link', { name: 'In Search of an Understandable Consensus Algorithm' })).toBeVisible();

    const citationReturn = reference.getByRole('link', { name: 'Back to citation 1' });
    await citationReturn.focus();
    await expect(citationReturn).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(/#cite-call-1$/);

    const footnote = page.locator('article a.footnote-ref');
    await footnote.focus();
    await expect(footnote).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(/#fn:aside$/);
    const footnoteReturn = page.locator('article a.footnote-backref');
    await footnoteReturn.focus();
    await expect(footnoteReturn).toBeFocused();
    await page.keyboard.press('Enter');
    await expect(page).toHaveURL(/#fnref:aside$/);
  });
}
