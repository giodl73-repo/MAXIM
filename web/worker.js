import init, { SearchIndex } from './pkg/maxim_search.js';
let titles, loadingFullIndex, fullIndex, generation;

async function verifiedBytes(path, expectedDigest) {
  const response = await fetch(path, { cache: 'no-cache' });
  if (!response.ok) throw new Error(`Search asset download failed: ${path} (${response.status})`);
  const bytes = await response.arrayBuffer();
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  const hex = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, '0')).join('');
  if (hex !== expectedDigest) throw new Error(`Search asset differs from its build: ${path}`);
  return bytes;
}
async function loadIndex(path, digest) {
  const bytes = await verifiedBytes(path, digest);
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  return new SearchIndex(await new Response(stream).text());
}

function sendResults(index, data, preview) {
  const start = performance.now();
  const result = JSON.parse(index.search_dewey(data.query, data.section, data.dewey, data.limit));
  const suggestion = !preview && !result.total
    ? index.suggest(data.query, data.section, data.dewey) : null;
  self.postMessage({
    type: preview ? 'preview-results' : 'results', generation, id: data.id,
    ...result, suggestion, count: index.count(), ms: performance.now() - start,
  });
}

self.onmessage = async ({ data }) => {
  try {
    if (data.type === 'init') {
      generation = data.generation;
      const start = performance.now();
      const [, titleIndex] = await Promise.all([
        verifiedBytes('./pkg/maxim_search_bg.wasm', '__WASM_SHA256__')
          .then(wasm => init({ module_or_path: wasm })),
        verifiedBytes('./title-index.json.gz', '__TITLE_SHA256__'),
      ]);
      const stream = new Blob([titleIndex]).stream().pipeThrough(new DecompressionStream('gzip'));
      titles = new SearchIndex(await new Response(stream).text());
      self.postMessage({
        type: 'ready', preview: true, generation, count: titles.count(),
        sections: JSON.parse(titles.sections()), ms: performance.now() - start,
      });
    } else if (data.type === 'search' && (titles || fullIndex) && data.generation === generation) {
      if (!fullIndex) {
        sendResults(titles, data, true);
        loadingFullIndex ??= loadIndex('./index.json.gz', '__INDEX_GZIP_SHA256__');
        fullIndex = await loadingFullIndex;
        titles?.free();
        titles = null;
      }
      sendResults(fullIndex, data, false);
    }
  } catch (error) {
    self.postMessage({ type: 'error', generation, id: data.id, message: String(error) });
  }
};
