import init, { SearchIndex } from './pkg/maxim_search.js';
let titles, guideTitles, accentedTerms, loadingFullIndex, fullIndex, generation;
let fullUnavailable = false;
const FULL_DOWNLOAD_TIMEOUT_MS = 90_000;

async function verifiedBytes(path, expectedDigest, signal) {
  const response = await fetch(path, { cache: 'no-cache', signal });
  if (!response.ok) throw new Error(`Search asset download failed: ${path} (${response.status})`);
  const bytes = await response.arrayBuffer();
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  const hex = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, '0')).join('');
  if (hex !== expectedDigest) throw new Error(`Search asset differs from its build: ${path}`);
  return bytes;
}
async function loadIndex(path, digest, signal) {
  const bytes = await verifiedBytes(path, digest, signal);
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
    const title = guideTitles[guideRoute(entry)] || '';
    const found = new Set(words(`${title} ${entry.title}`));
    return [...expected].every(word => found.has(word));
  });
}

// Terms used by the library for common reader wording. Each suggestion is
// checked against the current module and Dewey selection before it is shown.
const relatedTopics = [
  [/\btides?\b.*\b(?:change|rise|fall|day|daily)\b/u, 'tides'],
  [/\btwo (?:houses|chambers)\b.*\b(?:parliament|legislature|congress)\b/u, 'bicameral'],
  [/\b(?:raising|raise|higher) interest rates\b.*\binflation\b/u, 'interest rates inflation'],
  [/\blanguages? change (?:over )?time\b/u, 'language change'],
  [/\bhome ventilation\b/u, 'building ventilation'],
  [/\bweb accessibility\b/u, 'WCAG'],
  [/\bjazz improvisation\b/u, 'jazz theory'],
  [/\bbread fermentation\b/u, 'sourdough'],
];

const guideRoute = entry => entry.url.split('#', 1)[0];

function groupResults(hits) {
  const guides = new Set();
  const first = [];
  const more = [];
  for (const hit of hits) {
    const route = guideRoute(hit.entry);
    if (guides.has(route)) more.push(hit);
    else {
      guides.add(route);
      first.push(hit);
    }
  }
  return [...first, ...more];
}

function sendResults(index, data, type) {
  const titlesOnly = type !== 'results';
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
  if (!titlesOnly && !result.total) {
    suggestion = index.suggest(result.keywords, data.section, data.dewey);
  } else if (!titlesOnly && result.total <= 5 && !titleMatches(result, result.keywords)) {
    const broader = index.suggest(result.keywords, data.section, data.dewey);
    if (broader && titleMatches(run(broader), broader)) suggestion = broader;
  }
  let relatedTopic = null;
  if (!titlesOnly) {
    const normalized = words(data.query).join(' ');
    const match = relatedTopics.find(([pattern]) => pattern.test(normalized));
    if (match && run(match[1]).total) relatedTopic = match[1];
  }
  if (relatedTopic?.toLowerCase() === suggestion?.toLowerCase()) suggestion = null;
  result.hits = groupResults(result.hits);
  for (const {entry} of result.hits) {
    entry.guideTitle = guideTitles[guideRoute(entry)];
  }
  self.postMessage({
    type, generation, id: data.id,
    ...result, suggestion, relatedTopic, count: index.count(), ms: performance.now() - start,
  });
}

function startFullDownload() {
  const controller = new AbortController();
  const signal = AbortSignal.any([controller.signal, AbortSignal.timeout(FULL_DOWNLOAD_TIMEOUT_MS)]);
  const promise = loadIndex('./index.json.gz', '__INDEX_GZIP_SHA256__', signal).catch(() => null);
  return {controller, promise};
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
    } else if (data.type === 'browse' && titles && data.generation === generation) {
      const page = JSON.parse(titles.browse_guides(data.section, data.dewey, data.page, data.limit));
      self.postMessage({type: 'browse-results', id: data.id, generation, ...page});
    } else if (data.type === 'search' && titles && data.generation === generation) {
      if (data.titleOnly) {
        if (loadingFullIndex && !fullIndex) {
          loadingFullIndex.controller.abort();
          loadingFullIndex = null;
        }
        sendResults(titles, data, 'title-only-results');
        return;
      }
      if (data.retryFull && fullUnavailable) {
        fullUnavailable = false;
        loadingFullIndex = null;
      }
      if (fullUnavailable) {
        sendResults(titles, data, 'title-results');
        return;
      }
      if (!fullIndex) {
        sendResults(titles, data, 'preview-results');
        const download = loadingFullIndex ??= startFullDownload();
        const loaded = await download.promise;
        if (loadingFullIndex !== download) {
          // An explicit titles-only search cancelled this request.
          return;
        }
        if (!loaded) {
          fullUnavailable = true;
          sendResults(titles, data, 'title-results');
          return;
        }
        fullIndex = loaded;
      }
      sendResults(fullIndex, data, 'results');
    }
  } catch (error) {
    self.postMessage({ type: 'error', generation, id: data.id, message: String(error) });
  }
};
