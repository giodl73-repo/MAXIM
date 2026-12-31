/** Capture the browser search worker's ranked results for CHARTER SEARCH. */
import { readFile, writeFile } from 'node:fs/promises';
import { createReadStream } from 'node:fs';
import { createServer } from 'node:http';
import { resolve } from 'node:path';
import { chromium } from 'playwright';

const [directory, output] = process.argv.slice(2);
if (!output) throw new Error('Usage: node tools/capture-explore-search.mjs EXPLORE_DIR RESULTS.json');
const plan = JSON.parse(await readFile(new URL('./explore-search-plan.json', import.meta.url)));
const manifest = JSON.parse(await readFile(resolve(directory, 'BUILD-MANIFEST.json')));
const assets = new Map([
  ['worker.js', 'text/javascript'], ['pkg/maxim_search.js', 'text/javascript'],
  ['pkg/maxim_search_bg.wasm', 'application/wasm'], ['index.json.gz', 'application/gzip'],
  ['title-index.json.gz', 'application/gzip'],
]);
const server = createServer((request, response) => {
  const name = request.url.slice(1);
  if (!name) {
    response.writeHead(200, { 'Content-Type': 'text/html' }).end('<!doctype html><title>Explore search replay</title>');
    return;
  }
  const type = assets.get(name);
  if (!type) {
    response.writeHead(404).end();
    return;
  }
  const stream = createReadStream(resolve(directory, name));
  stream.once('open', () => {
    response.writeHead(200, { 'Content-Type': type });
    stream.pipe(response);
  });
  stream.once('error', () => response.destroy());
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
let browser;
try {
  browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(`http://127.0.0.1:${server.address().port}/`);
  const cases = await page.evaluate(async plan => {
    const worker = new Worker('./worker.js', { type: 'module' });
    function request(message, expected) {
      return new Promise((resolve, reject) => {
        const timeout = setTimeout(() => reject(Error('Search worker response timed out')), 100_000);
        worker.onmessage = ({data}) => {
          if (data.type === 'error' || data.type === 'title-results') {
            clearTimeout(timeout);
            reject(Error(data.message ?? 'Full-text WASM unavailable'));
          } else if (data.type === expected) {
            clearTimeout(timeout);
            resolve(data);
          }
        };
        worker.onerror = error => {
          clearTimeout(timeout);
          reject(Error(error.message));
        };
        worker.postMessage({ generation: 1, ...message });
      });
    }
    try {
      await request({type:'init'}, 'ready');
      const observed = [];
      for (const [index, test] of plan.cases.entries()) {
        const filters = test.filters ?? {};
        const titleOnly = filters.mode === 'titles';
        const result = await request({
          type:'search', id:index + 1, query:test.query, section:filters.module ?? '',
          dewey:'', limit:20, titleOnly,
        }, titleOnly ? 'title-only-results' : 'results');
        const hits = result.hits.slice(0, plan.window).map(({entry}) => ({
          id:entry.url,
          facets:{
            module:entry.section,
            mode:result.type === 'title-only-results' ? 'titles' : 'full',
          },
        }));
        observed.push({id:test.id, query:test.query, filters, total:result.total, hits});
      }
      return observed;
    } finally {
      worker.terminate();
    }
  }, plan);
  const result = {
    schema:'charter.search-results.v1', revision:manifest.source_commit,
    command:'node tools/capture-explore-search.mjs EXPLORE_DIR RESULTS.json', cases,
  };
  await writeFile(output, JSON.stringify(result, null, 2) + '\n');
} finally {
  await browser?.close();
  server.close();
}
