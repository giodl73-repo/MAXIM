import { test, expect } from 'playwright/test';

test('real WASM searches guides under a project prefix', async ({ page }) => {
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  const wasm = page.waitForResponse(response => response.url().endsWith('.wasm'));
  await page.goto('/MAXIM/explore/?q=rust%20ownership');
  expect((await wasm).status()).toBe(200);
  await expect(page.locator('#submit')).toBeEnabled({ timeout: 90_000 });
  await expect(page.locator('.result').first()).toBeVisible();
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
  const target = await page.locator('.result h3 a').first().getAttribute('href');
  expect(new URL(target).pathname).toMatch(/^\/MAXIM\//);
  const response = await page.request.get(target);
  expect(response.ok()).toBeTruthy();
  await page.locator('#section').selectOption('languages');
  await expect(page.locator('.result .module').first()).toHaveText('languages');
  await page.locator('#query').fill('zzzznomatchingentryzzzz');
  await page.locator('#query').press('Enter');
  await expect(page.locator('#status')).toContainText('No matches');
  await expect(page.locator('.result')).toHaveCount(0);
  await page.locator('#query').fill(Array.from({ length: 17 }, (_, i) => `word${i}`).join(' '));
  await page.locator('#query').press('Enter');
  await expect(page.locator('#status')).toContainText('Use up to 16');
  await page.locator('#query').fill('');
  await page.locator('#query').press('Enter');
  await expect(page.locator('#status')).toContainText(/guides .*page 1 of/);
  await page.locator('#section').selectOption('');
  await expect(page.locator('#status')).toContainText('Choose a starting point');
  expect(errors).toEqual([]);
});

test('mobile search is usable and has no horizontal overflow', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/MAXIM/');
  await page.locator('header label[for="__drawer"]').click();
  await page.locator('.md-nav--primary').getByRole('link', { name: 'Explore', exact: true }).click();
  await expect(page).toHaveURL(/\/MAXIM\/explore\/$/);
  await expect(page.locator('#submit')).toBeEnabled({ timeout: 90_000 });
  await page.getByRole('button', { name: 'Entropy', exact: true }).click();
  await expect(page.locator('.result').first()).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy();
  const target = page.locator('.result h3 a').first();
  const href = await target.getAttribute('href');
  expect(new URL(href).pathname).toMatch(/^\/MAXIM\//);
  await target.click();
  await expect(page).toHaveURL(href);
  await expect(page.locator('article h1').first()).toBeVisible();
});

test('failed index download offers a readable recovery route', async ({ page }) => {
  await page.route('**/explore/index.json.gz', route => route.fulfill({ status: 503, body: 'unavailable' }));
  await page.goto('/MAXIM/explore/?q=entropy');
  await expect(page.locator('#status')).toContainText('Full text unavailable');
  await expect(page.getByRole('button', { name: 'Retry full-text search', exact: true })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Read the library' })).toBeVisible();
});

test('cold mobile search shows title results while full text is downloading', async ({page}) => {
  await page.setViewportSize({width: 390, height: 844});
  let release;
  const held = new Promise(resolve => { release = resolve; });
  let requested = false;
  await page.route('**/explore/index.json.gz', async route => {
    requested = true;
    await held;
    await route.continue();
  });
  try {
    await page.goto('/MAXIM/explore/');
    await expect(page.locator('#submit')).toBeEnabled();
    expect(requested).toBe(false);
    await page.locator('#query').fill('entropy');
    await page.locator('#query').press('Enter');
    await expect(page.locator('#status')).toContainText('title matches');
    await expect(page.locator('.result').first()).toBeVisible();
  } finally {
    release();
  }
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
});

test('Dewey filters persist and zero-hit corrections are opt-in', async ({page}) => {
  await page.goto('/MAXIM/explore/?q=history&dewey=9');
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
  await expect(page.locator('#dewey')).toHaveValue('9');
  await expect(page.locator('#dewey option[value="9"]')).toHaveText(/History and geography \([1-9]/);
  await expect(page.locator('#dewey option[value="910"]')).toHaveText(/Geography and travel/);
  await page.locator('#dewey').selectOption('910');
  await expect(page).toHaveURL(/dewey=910/);
  await expect(page.locator('#status')).toContainText('entries');

  await page.locator('#dewey').selectOption('');
  await page.locator('#query').fill('entropyy');
  await page.locator('#query').press('Enter');
  await expect(page.locator('#status')).toContainText('No matches');
  const correction = page.getByRole('button', {name: 'Try “entropy”'});
  await expect(correction).toBeVisible();
  await expect(page.locator('#query')).toHaveValue('entropyy');
  await correction.click();
  await expect(page.locator('#query')).toHaveValue('entropy');
  await expect(page.locator('#status')).toContainText('entries');
});

test('natural questions show the search keywords and the source guide', async ({page}) => {
  await page.goto('/MAXIM/explore/?q=why%20is%20the%20sky%20blue');
  await expect(page.locator('#status')).toContainText('keywords: sky blue', {timeout: 90_000});
  await expect(page.locator('#query')).toHaveValue('why is the sky blue');
  await expect(page.locator('.result h3').first()).toContainText(/Scattering/i);
  await expect(page.locator('.result .guide-title').first()).toBeVisible();
});

test('unaccented topic searches can find the accented guide title', async ({page}) => {
  await page.goto('/MAXIM/explore/?q=el%20nino');
  await expect(page.locator('#status')).toContainText(/keywords: el ni\u00f1o/, {timeout: 90_000});
  await expect(page.locator('#query')).toHaveValue('el nino');
  await expect(page.locator('.result h3').first()).toContainText(/El Ni\u00f1o/i);
});

test('everyday wording offers library terms without rewriting the question', async ({page}) => {
  const question = 'why do some countries have two houses of parliament';
  await page.goto(`/MAXIM/explore/?q=${encodeURIComponent(question)}`);
  const topic = page.getByRole('button', {name: 'Related topic: bicameral'});
  await expect(topic).toBeVisible({timeout: 90_000});
  await expect(page.locator('#query')).toHaveValue(question);
  await topic.click();
  await expect(page.locator('#query')).toHaveValue('bicameral');
  await expect(page.locator('.result h3').first()).toContainText(/bicameral/i);
});

test('the first results favor distinct guides over repeated sections', async ({page}) => {
  await page.goto('/MAXIM/explore/?q=ocean%20acidification');
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
  const paths = await page.locator('.result h3 a').evaluateAll(links => links.slice(0, 3).map(link => new URL(link.href).pathname));
  expect(paths).toHaveLength(3);
  expect(new Set(paths).size).toBe(3);
});

test('browse a Dewey division and share a page without fetching full text', async ({page}) => {
  let downloaded = false;
  page.on('request', request => { if (request.url().endsWith('/index.json.gz')) downloaded = true; });
  await page.goto('/MAXIM/explore/');
  await page.locator('#dewey').selectOption('910');
  await expect(page.locator('#status')).toContainText(/guides .*page 1 of/);
  await expect(page.locator('.result')).toHaveCount(20);
  const first = await page.locator('.result h3 a').first().getAttribute('href');
  await page.getByRole('button', {name: 'Next page'}).click();
  await expect(page).toHaveURL(/dewey=910&page=2/);
  await expect(page.locator('#status')).toContainText('page 2 of');
  await expect(page.locator('#results-title')).toBeFocused();
  await expect(page.locator('.result h3 a').first()).not.toHaveAttribute('href', first);
  await page.reload();
  await expect(page.locator('#status')).toContainText('page 2 of');
  await page.getByRole('button', {name: 'Previous page'}).click();
  await expect(page.locator('.result h3 a').first()).toHaveAttribute('href', first);
  expect(downloaded).toBe(false);
});

test('titles-only links restore the mode and avoid full-text downloads', async ({page}) => {
  let downloads = 0;
  page.on('request', request => { if (request.url().endsWith('/index.json.gz')) downloads++; });
  await page.goto('/MAXIM/explore/?q=entropy&mode=titles');
  const mode = page.getByRole('checkbox', {name: 'Search guide titles only'});
  await expect(mode).toBeChecked();
  await expect(page.locator('#status')).toContainText(/title matches .* showing/);
  await expect(page.locator('.result h3').first()).toContainText(/entropy/i);
  await page.reload();
  await expect(mode).toBeChecked();
  await expect(page.locator('#status')).toContainText('title matches');
  expect(downloads).toBe(0);
  await mode.uncheck();
  await expect(page).not.toHaveURL(/mode=titles/);
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
  expect(downloads).toBe(1);
  await mode.check();
  await expect(page.locator('#status')).toContainText(/title matches .* showing/);
  expect(downloads).toBe(1);
});

test('a filtered title search can broaden without loading full text', async ({page}) => {
  let downloads = 0;
  page.on('request', request => { if (request.url().endsWith('/index.json.gz')) downloads++; });
  await page.goto('/MAXIM/explore/?q=entropy&module=botany&dewey=580&mode=titles');
  await expect(page.locator('#status')).toContainText('No title matches');
  await page.getByRole('button', {name: 'Search titles in all modules and subjects'}).click();
  await expect(page.locator('.result h3').first()).toContainText(/entropy/i);
  await expect(page).toHaveURL(/q=entropy&mode=titles$/);
  await expect(page.getByRole('checkbox', {name: 'Search guide titles only'})).toBeChecked();
  expect(downloads).toBe(0);
});

test('switching a running search to titles-only keeps the title matches', async ({page}) => {
  let release;
  let downloads = 0;
  const held = new Promise(resolve => { release = resolve; });
  await page.route('**/explore/index.json.gz', async route => {
    if (++downloads > 1) {
      await route.continue();
      return;
    }
    await held;
    await route.fulfill({status: 503, body: 'cancelled request'});
  });
  try {
    const requested = page.waitForRequest('**/explore/index.json.gz');
    await page.goto('/MAXIM/explore/?q=entropy');
    await requested;
    const aborted = page.waitForEvent('requestfailed', {
      predicate: request => request.url().endsWith('/index.json.gz'),
    });
    await page.getByRole('checkbox', {name: 'Search guide titles only'}).check();
    expect((await aborted).failure().errorText).toMatch(/ABORTED/);
    await expect(page.locator('#status')).toContainText(/title matches .* showing/);
    await expect(page.locator('#stop')).toBeHidden();
  } finally {
    release();
  }
  await expect(page.locator('#retry-full')).toBeHidden();
  await expect(page).toHaveURL(/mode=titles/);
  await page.getByRole('checkbox', {name: 'Search guide titles only'}).uncheck();
  await expect(page.locator('#status')).toContainText('entries', {timeout: 90_000});
  expect(downloads).toBe(2);
});
