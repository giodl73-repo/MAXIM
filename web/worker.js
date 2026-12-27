import init, { SearchIndex } from './pkg/maxim_search.js';
let titles, guideTitles, accentedTerms, loadingFullIndex, fullIndex, generation;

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

const words = text => text.toLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
const withoutAccents = text => text.normalize('NFD').replace(/\p{M}/gu, '');

function guideVocabulary(titlesByUrl) {
  const forms = new Map();
  for (const title of Object.values(titlesByUrl)) {
    for (const term of words(title)) {
      const plain = withoutAccents(term);
      if (plain === term) continue;
      if (!forms.has(plain)) forms.set(plain, new Set());
      forms.get(plain).add(term);
    }
  }
  return forms;
}

function titleMatches(result, keywords) {
  const expected = new Set(words(keywords));
  return result.hits.slice(0, 3).some(({entry}) => {
    const title = guideTitles[entry.url.split('#', 1)[0]] || '';
    const found = new Set(words(`${title} ${entry.title}`));
    return [...expected].every(word => found.has(word));
  });
}

function sendResults(index, data, preview) {
  const start = performance.now();
  const run = query => JSON.parse(index.search_learning(query, data.section, data.dewey, data.limit));
  let result = run(data.query);
  if (!titleMatches(result, result.keywords)) {
    const candidates = words(result.keywords);
    let attempts = 0;
    alternate: for (const [position, word] of candidates.entries()) {
      for (const spelling of accentedTerms.get(word) || []) {
        if (++attempts > 4) break alternate;
        const corrected = [...candidates];
        corrected[position] = spelling;
        const spellingQuery = corrected.join(' ');
        const alternative = run(spellingQuery);
        if (titleMatches(alternative, spellingQuery)) {
          result = alternative;
          break alternate;
        }
      }
    }
  }
  let suggestion = null;
  if (!preview && !result.total) {
    suggestion = index.suggest(result.keywords, data.section, data.dewey);
  } else if (!preview && result.total <= 5 && !titleMatches(result, result.keywords)) {
    const broader = index.suggest(result.keywords, data.section, data.dewey);
    if (broader && titleMatches(run(broader), broader)) suggestion = broader;
  }
  for (const {entry} of result.hits) {
    entry.guideTitle = guideTitles[entry.url.split('#', 1)[0]];
  }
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
      guideTitles = JSON.parse(titles.guide_titles());
      accentedTerms = guideVocabulary(guideTitles);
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
