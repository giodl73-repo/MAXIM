import { defineConfig } from 'playwright/test';
const externalBaseURL = process.env.MAXIM_BROWSER_BASE_URL;

export default defineConfig({
  testDir: './tests/browser',
  timeout: 120_000,
  use: {
    baseURL: externalBaseURL || 'http://127.0.0.1:8765', browserName: 'chromium',
    trace: 'retain-on-failure', screenshot: 'only-on-failure',
    launchOptions: process.env.MAXIM_BROWSER_PATH ? { executablePath: process.env.MAXIM_BROWSER_PATH } : {},
  },
  webServer: externalBaseURL ? undefined : { command: 'python -m http.server 8765 --bind 127.0.0.1 --directory site', url: 'http://127.0.0.1:8765/MAXIM/explore/', reuseExistingServer: !process.env.CI },
});
