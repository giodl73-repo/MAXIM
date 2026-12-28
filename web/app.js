const $ = (selector) => document.querySelector(selector);
const query = $('#query'), section = $('#section'), status = $('#status'), results = $('#results');
const dewey = $('#dewey'), alternatives = $('#alternatives'), titlesOnly = $('#titles-only');
const classes = [
  'Information and general works', 'Philosophy and psychology', 'Religion',
  'Social sciences', 'Language', 'Science and mathematics',
  'Technology and applied sciences', 'Arts and recreation', 'Literature', 'History and geography',
];
// Reader-facing labels in Dewey division order.
const divisionNames = [
  ['General works and computing', 'Bibliographies', 'Libraries and information', 'Encyclopedias', 'Unassigned', 'Magazines and journals', 'Organizations and museums', 'News and publishing', 'Quotations and collections', 'Manuscripts and rare books'],
  ['Philosophy', 'Metaphysics', 'Knowledge and human nature', 'Parapsychology and occultism', 'Schools of philosophy', 'Psychology', 'Logic', 'Ethics', 'Ancient and Eastern philosophy', 'Modern Western philosophy'],
  ['Religion', 'Philosophy of religion', 'The Bible', 'Christian theology', 'Christian practice', 'Pastoral practice', 'Church and society', 'History of Christianity', 'Christian denominations', 'Other religions'],
  ['Social sciences', 'Statistics', 'Politics and government', 'Economics', 'Law', 'Public administration', 'Social services', 'Education', 'Commerce and transport', 'Customs and folklore'],
  ['Language', 'Linguistics', 'English', 'Germanic languages', 'French and related languages', 'Italian and related languages', 'Spanish and Portuguese', 'Latin', 'Classical Greek', 'Other languages'],
  ['Science', 'Mathematics', 'Astronomy', 'Physics', 'Chemistry', 'Earth sciences', 'Fossils and prehistoric life', 'Life sciences', 'Plants', 'Animals'],
  ['Technology', 'Medicine and health', 'Engineering', 'Agriculture', 'Home and family', 'Management and business', 'Chemical engineering', 'Manufacturing', 'Manufactured products', 'Building and construction'],
  ['Arts', 'Landscape and urban design', 'Architecture', 'Sculpture and ceramics', 'Drawing and decorative arts', 'Painting', 'Printmaking', 'Photography and digital art', 'Music', 'Sports and performing arts'],
  ['Literature', 'American literature in English', 'English literature', 'Germanic literature', 'French literature', 'Italian literature', 'Spanish and Portuguese literature', 'Latin literature', 'Classical Greek literature', 'Other literatures'],
  ['General history', 'Geography and travel', 'Biography and genealogy', 'Ancient history and archaeology', 'Europe', 'Asia', 'Africa', 'North America', 'South America', 'Oceania and other regions'],
];
let fullReady = false;
function deweyOptions(counts) {
  const selected = dewey.value || new URLSearchParams(location.search).get('dewey');
  dewey.replaceChildren(new Option('All subjects', ''));
  classes.forEach((name, index) => {
    const group = document.createElement('optgroup');
    group.label = name;
    const code = String(index);
    const start = index * 100;
    const divisions = Array.from({length: 10}, (_, offset) => String(start + 10 * offset).padStart(3, '0'));
    const label = (text, count) => counts ? `${text} (${count.toLocaleString()})` : text;
    const total = divisions.reduce((sum, division) => sum + (counts?.[division] || 0), 0);
    group.append(new Option(label(`${code}00–${code}99 · ${name}`, total), code));
    divisions.forEach((division, offset) => {
      group.append(new Option(label(`${divisionNames[index][offset]} (${division})`, counts?.[division] || 0), division));
    });
    dewey.append(group);
  });
  if (Array.from(dewey.options).some(option => option.value === selected)) dewey.value = selected;
}
const INITIALIZATION_TIMEOUT_MS = 120_000, SEARCH_TIMEOUT_MS = 15_000;
let worker, ready = false, request = 0, generation = 0, limit = 20, timer;
let bootTimer, computeTimer, activeRequest = null, pending = null;
const params = new URLSearchParams(location.search);
const requestedPage = Number(params.get('page'));
let guidePage = Number.isSafeInteger(requestedPage) && requestedPage > 0 ? requestedPage : 1;
const pageSize = 20;
let focusBrowsePage = false;
query.value = (params.get('q') || '').slice(0, 512);
titlesOnly.checked = params.get('mode') === 'titles';

function clearResults() {
  results.replaceChildren();
  alternatives.replaceChildren(); alternatives.hidden = true;
  $('#more').hidden = true; $('#guide-pages').hidden = true; $('#retry-full').hidden = true;
}
function retire() {
  generation++;
  request++;
  clearTimeout(timer); clearTimeout(bootTimer); clearTimeout(computeTimer);
  pending = null; activeRequest = null;
  if (worker) {
    worker.onmessage = null; worker.onerror = null;
    worker.terminate(); worker = null;
  }
  ready = false; fullReady = false;
}
function fail(message) {
  retire();
  $('#submit').disabled = true;
  section.disabled = true; dewey.disabled = true; titlesOnly.disabled = true;
  clearResults();
  $('#stop').hidden = true; $('#retry').hidden = false;
  $('#results-title').textContent = 'Choose another path';
  status.textContent = message + ' Retry search, or browse the library above.';
}
function invalidate() {
  request++; pending = null;
  clearResults();
}
function dispatch() {
  if (!ready || (fullReady && activeRequest !== null) || !pending) return;
  clearTimeout(computeTimer);
  const message = pending; pending = null; activeRequest = message.id;
  $('#stop').hidden = false;
  computeTimer = setTimeout(() => fail('Search took too long and was stopped.'), fullReady ? SEARCH_TIMEOUT_MS : INITIALIZATION_TIMEOUT_MS);
  try { worker.postMessage(message); }
  catch { fail('Search could not run.'); }
}
function search(retryFull = false) {
  focusBrowsePage = false;
  clearTimeout(timer);
  invalidate();
  if (!ready) return;
  const q = query.value.trim();
  const browsing = !q && !!(section.value || dewey.value);
  const next = new URL(location.href);
  q ? next.searchParams.set('q', q) : next.searchParams.delete('q');
  section.value ? next.searchParams.set('module', section.value) : next.searchParams.delete('module');
  dewey.value ? next.searchParams.set('dewey', dewey.value) : next.searchParams.delete('dewey');
  titlesOnly.checked ? next.searchParams.set('mode', 'titles') : next.searchParams.delete('mode');
  browsing && guidePage > 1 ? next.searchParams.set('page', guidePage) : next.searchParams.delete('page');
  history.replaceState(null, '', next);
  if (browsing) {
    status.textContent = 'Finding guides…';
    pending = {type: 'browse', section: section.value, dewey: dewey.value, page: Math.min(guidePage, 0xffffffff), limit: pageSize, id: request, generation};
    dispatch();
    return;
  }
  if (!q) {
    deweyOptions();
    $('#results-title').textContent = 'A world of connections';
    status.textContent = 'Choose a starting point above, or search for an idea.';
    return;
  }
  const words = new Set(q.toLowerCase().match(/[\p{L}\p{N}]+/gu) || []);
  if (new TextEncoder().encode(q).length > 512 || words.size > 16) {
    status.textContent = 'Use up to 16 different words and 512 UTF-8 bytes.';
    return;
  }
  status.textContent = 'Searching…';
  pending = { type: 'search', query: q, retryFull, titleOnly: titlesOnly.checked, section: section.value, dewey: dewey.value, limit, id: request, generation };
  dispatch();
}
function highlight(parent, text, keywords) {
  // Text nodes only: guide content and queries never become HTML.
  const words = [...new Set(keywords.toLocaleLowerCase().match(/[\p{L}\p{N}]+/gu) || [])];
  const expression = words.length ? new RegExp(`(${words.join('|')})`, 'giu') : null;
  for (const chunk of expression ? text.split(expression) : [text]) {
    if (words.includes(chunk.toLocaleLowerCase())) {
      const mark = document.createElement('mark'); mark.textContent = chunk; parent.append(mark);
    } else parent.append(document.createTextNode(chunk));
  }
}
function excerpt(text, keywords) {
  const words = keywords.toLocaleLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
  const lower = text.toLocaleLowerCase();
  const positions = words.map(word => lower.indexOf(word)).filter(position => position >= 0);
  const position = positions.length ? Math.min(...positions) : 0;
  const start = Math.max(0, position - 70), end = Math.min(text.length, start + 300);
  return `${start ? '…' : ''}${text.slice(start, end)}${end < text.length ? '…' : ''}`;
}
function offer(label, action) {
  const button = document.createElement('button');
  button.textContent = label;
  button.addEventListener('click', () => { action(); limit = 20; guidePage = 1; search(); });
  alternatives.append(button);
  alternatives.hidden = false;
}
function render(data, preview = false, browsing = false) {
  if (data.id !== request) return;
  results.replaceChildren();
  const titleFallback = data.type === 'title-results';
  const titleOnly = data.type === 'title-only-results';
  if (!browsing && !titleFallback && !titleOnly) {
    $('#results-title').textContent = data.total ? 'Your next discovery' : 'Try another path';
    status.textContent = data.total ? `${data.total.toLocaleString()} entries · ${data.ms.toFixed(1)} ms · showing ${data.hits.length}` : 'No matches. Try fewer words or choose all modules.';
  }
  deweyOptions(data.divisions || {});
  if (browsing) {
    guidePage = data.page;
    const url = new URL(location.href);
    guidePage > 1 ? url.searchParams.set('page', guidePage) : url.searchParams.delete('page');
    history.replaceState(null, '', url);
    $('#results-title').textContent = 'Browse guides';
    status.textContent = data.total
      ? `${data.total.toLocaleString()} guides · page ${data.page} of ${data.pages}`
      : 'No guides match these filters.';
    $('#guide-pages').hidden = data.pages <= 1;
    $('#prev-page').disabled = data.page <= 1;
    $('#next-page').disabled = data.page >= data.pages;
    if (!data.total && section.value && dewey.value) {
      offer('Show all subjects in this module', () => { dewey.value = ''; });
    }
  } else if (titleOnly) {
    $('#results-title').textContent = 'Guide title results';
    status.textContent = data.total
      ? `${data.total.toLocaleString()} title matches · showing ${data.hits.length}`
      : 'No title matches. Try another term or search the full text.';
    if (!data.total) {
      if (section.value || dewey.value) {
        offer('Search titles in all modules and subjects', () => {
          section.value = ''; dewey.value = '';
        });
      }
      offer('Search full text', () => { titlesOnly.checked = false; });
    }
  } else if (titleFallback) {
    $('#results-title').textContent = 'Guide title results';
    status.textContent = data.total
      ? `Full text unavailable · ${data.total.toLocaleString()} title matches`
      : 'Full text unavailable · no title matches. Try a shorter topic or clear a filter.';
    $('#retry-full').hidden = false;
    if (!data.total && (section.value || dewey.value)) {
      offer('Search titles in all subjects', () => { section.value = ''; dewey.value = ''; });
    }
  } else if (preview) {
    status.textContent = data.total
      ? `${data.total.toLocaleString()} title matches · loading full-text search…`
      : 'Looking in all guide text…';
  } else {
    if (data.relatedTopic) offer(`Related topic: ${data.relatedTopic}`, () => { query.value = data.relatedTopic; });
    if (data.suggestion) offer(`Try “${data.suggestion}”`, () => { query.value = data.suggestion; });
    if ((!data.total || data.question) && (section.value || dewey.value)) offer('Search all modules and subjects', () => {
      section.value = ''; dewey.value = '';
    });
  }
  const keywords = data.keywords || query.value;
  if (data.keywords && data.keywords !== query.value && !preview && data.total) {
    status.textContent += ` · keywords: ${data.keywords}`;
  }
  const base = new URL('../', location.href);
  for (const { entry } of data.hits) {
    const url = new URL(entry.url, base);
    if (url.origin !== base.origin || !url.pathname.startsWith(base.pathname)) continue;
    const article = document.createElement('article'); article.className = 'result';
    const module = document.createElement('span'); module.className = 'module'; module.textContent = entry.section.replaceAll('-', ' ');
    const heading = document.createElement('h3'), link = document.createElement('a'); link.href = url.href;
    highlight(link, entry.title, keywords); heading.append(link);
    const text = document.createElement('p');
    highlight(text, excerpt(entry.text, keywords), keywords);
    article.append(module, heading);
    if (entry.guideTitle && entry.guideTitle !== entry.title) {
      const guide = document.createElement('p');
      guide.className = 'guide-title';
      guide.textContent = entry.guideTitle;
      article.append(guide);
    }
    if (entry.text && !browsing) article.append(text);
    results.append(article);
  }
  $('#more').hidden = browsing || preview || data.hits.length >= data.total || limit >= 100;
  if (browsing && focusBrowsePage) {
    focusBrowsePage = false;
    $('#results-title').focus();
  }
}
$('#search-form').addEventListener('submit', (event) => { event.preventDefault(); clearTimeout(timer); limit = 20; guidePage = 1; search(); });
query.addEventListener('input', () => {
  clearTimeout(timer); invalidate(); limit = 20; guidePage = 1;
  if (ready) status.textContent = 'Waiting for your search…';
  timer = setTimeout(() => search(), 180);
});
for (const filter of [section, dewey, titlesOnly]) {
  filter.addEventListener('change', () => { limit = 20; guidePage = 1; search(); });
}
function moveGuidePage(offset) {
  guidePage += offset;
  search();
  focusBrowsePage = true;
}
$('#prev-page').addEventListener('click', () => moveGuidePage(-1));
$('#next-page').addEventListener('click', () => moveGuidePage(1));
$('#more').addEventListener('click', () => { limit += 20; search(); });
document.querySelectorAll('[data-query]').forEach((button) => button.addEventListener('click', () => { query.value = button.dataset.query; limit = 20; search(); query.focus(); }));
function start() {
  retire(); clearResults();
  const epoch = generation;
  $('#submit').disabled = true; section.disabled = true; dewey.disabled = true; titlesOnly.disabled = true;
  $('#stop').hidden = false; $('#retry').hidden = true;
  status.textContent = 'Loading guide titles…';
  $('#results-title').textContent = 'A world of connections';
  try {
    worker = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' });
    bootTimer = setTimeout(() => fail('The search library took too long to load and was stopped.'), INITIALIZATION_TIMEOUT_MS);
    worker.onerror = (event) => {
      if (epoch !== generation) return;
      event.preventDefault(); fail('Search could not load or run.');
    };
    worker.addEventListener('messageerror', () => { if (epoch === generation) fail('Search returned an unreadable response.'); });
    worker.onmessage = ({ data }) => {
      if (epoch !== generation || data.generation !== epoch) return;
      if (data.type === 'ready' && !ready) {
        clearTimeout(bootTimer); ready = true; fullReady = !data.preview;
        section.replaceChildren(new Option('All modules', ''));
        for (const name of data.sections) section.add(new Option(name.replaceAll('-', ' '), name));
        const selected = new URLSearchParams(location.search).get('module');
        if (data.sections.includes(selected)) section.value = selected;
        deweyOptions();
        $('#submit').disabled = false; section.disabled = false; dewey.disabled = false; titlesOnly.disabled = false; $('#stop').hidden = true;
        $('#engine').textContent = `${data.count.toLocaleString()} ${data.preview ? 'guide titles' : 'entries'} · Rust + WebAssembly · searches stay on your device`;
        search();
      } else if (data.type === 'preview-results' && data.id === activeRequest) {
        render(data, true);
      } else if (['results', 'browse-results', 'title-results', 'title-only-results'].includes(data.type) && data.id === activeRequest) {
        const browsing = data.type === 'browse-results';
        if (data.count != null) {
          const unit = data.type === 'results' ? 'entries' : 'guide titles';
          $('#engine').textContent = `${data.count.toLocaleString()} ${unit} · Rust + WebAssembly · searches stay on your device`;
        }
        if (data.type === 'results') fullReady = true;
        clearTimeout(computeTimer); activeRequest = null; $('#stop').hidden = true;
        render(data, false, browsing); dispatch();
      } else if (data.type === 'error' && (data.id == null || data.id === activeRequest)) fail('Search could not load or run.');
    };
    worker.postMessage({ type: 'init', generation: epoch });
  } catch { fail('Search could not load.'); }
}
$('#stop').addEventListener('click', () => fail('Search was stopped.'));
$('#retry').addEventListener('click', start);
$('#retry-full').addEventListener('click', () => search(true));
window.addEventListener('pagehide', retire);
window.addEventListener('pageshow', event => { if (event.persisted) start(); });
start();
