const normalize = text => ' ' + (text.normalize('NFKC').toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? []).join(' ') + ' ';
const intents = {
  understand: ['explanation', 'worked_example'],
  compare: ['comparison'],
  do: ['procedure', 'worked_example'],
  troubleshoot: ['troubleshooting', 'procedure'],
  find: ['article_lookup'],
};

export function resolveSearchLinks(lookup, { query, section = '', strict = false, intent = '', sense = '' }) {
  const wording = normalize(query);
  const matched = new Map();
  for (const [id, concept] of Object.entries(lookup.concepts)) {
    if ((concept.require_subject && !section) || (section && !concept.subjects.includes(section))) continue;
    const phrases = concept.aliases.map(normalize).filter(alias => alias !== '  ' && wording.includes(alias));
    if (phrases.length) matched.set(id, { label: concept.label, phrases });
  }
  const eligible = lookup.links.filter(link =>
    (!strict || !section || link.entry.section === section) &&
    link.concepts.every(id => matched.has(id))
  );
  if (!eligible.length) return { state: 'keep', passages: [], choices: [] };

  const collision = new Map();
  for (const link of eligible) {
    for (const id of link.concepts) {
      for (const phrase of matched.get(id).phrases) {
        if (!collision.has(phrase)) collision.set(phrase, new Set());
        collision.get(phrase).add(id);
      }
    }
  }
  const ambiguous = [...collision.values()].find(ids => ids.size > 1);
  if (ambiguous && !ambiguous.has(sense)) {
    return { state: 'choose', passages: [], choices: [...ambiguous].slice(0, 2).map(id => ({ id, label: matched.get(id).label })) };
  }

  const candidates = eligible.filter(link => !ambiguous || link.concepts.includes(sense));
  const inferredComparison = /\b(?:differences? between|compared? (?:with|to)|versus|vs)\b/.test(wording);
  const suitable = intents[intent || (inferredComparison ? 'compare' : '')];
  const taskMatches = candidates.filter(link => !suitable || suitable.includes(link.treatment));
  const ordered = [...taskMatches].sort((a, b) =>
    b.concepts.length - a.concepts.length ||
    Number(b.entry.section === section) - Number(a.entry.section === section) ||
    a.id.localeCompare(b.id)
  );
  return ordered.length
    ? { state: 'show', passages: ordered.map(link => ({ entry: link.entry, linkId: link.id })), choices: [] }
    : { state: 'keep', passages: [], choices: [] };
}
