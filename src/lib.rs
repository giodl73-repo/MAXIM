//! A precomputed inverted index shared by native tools and WebAssembly.
//! Queries intersect sorted posting lists; they never scan the full corpus.
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet};

const VERSION: u32 = 1;
const MAX_QUERY_TOKENS: usize = 16;
const MAX_RESULTS: usize = 100;

#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct Entry {
    pub title: String,
    pub url: String,
    pub section: String,
    pub text: String,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(from = "(usize, u32)", into = "(usize, u32)")]
struct Posting {
    doc: usize,
    weight: u32,
}

impl From<(usize, u32)> for Posting {
    fn from((doc, weight): (usize, u32)) -> Self {
        Self { doc, weight }
    }
}

impl From<Posting> for (usize, u32) {
    fn from(posting: Posting) -> Self {
        (posting.doc, posting.weight)
    }
}

#[derive(Debug, Serialize, Deserialize)]
pub struct Index {
    version: u32,
    entries: Vec<Entry>,
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    divisions: Vec<String>,
    terms: BTreeMap<String, Vec<Posting>>,
}

#[derive(Debug, Serialize)]
pub struct Hit<'a> {
    pub entry: &'a Entry,
    pub score: f64,
}

#[derive(Debug, Serialize)]
pub struct Results<'a> {
    pub total: usize,
    pub hits: Vec<Hit<'a>>,
}

#[derive(Debug, Serialize)]
pub struct DeweyResults<'a> {
    #[serde(flatten)]
    pub results: Results<'a>,
    pub divisions: BTreeMap<&'a str, usize>,
}

#[derive(Debug, Serialize)]
pub struct GuidePage<'a> {
    #[serde(flatten)]
    pub matches: DeweyResults<'a>,
    pub page: usize,
    pub pages: usize,
}

#[derive(Debug, Serialize)]
pub struct LearningResults<'a> {
    #[serde(flatten)]
    pub matches: DeweyResults<'a>,
    pub keywords: String,
    pub question: bool,
}

fn question_terms(query: &str) -> Option<String> {
    let words = tokenize(query);
    let first = words.first()?.as_str();
    if !matches!(
        first,
        "how" | "why" | "what" | "when" | "where" | "who" | "can" | "does" | "do" | "is" | "are"
    ) {
        return None;
    }
    let keywords = words
        .into_iter()
        .filter(|word| {
            !matches!(
                word.as_str(),
                "how"
                    | "why"
                    | "what"
                    | "when"
                    | "where"
                    | "who"
                    | "can"
                    | "could"
                    | "does"
                    | "do"
                    | "did"
                    | "is"
                    | "are"
                    | "was"
                    | "were"
                    | "the"
                    | "a"
                    | "an"
                    | "of"
                    | "to"
                    | "in"
                    | "on"
                    | "for"
                    | "my"
                    | "i"
                    | "me"
                    | "you"
                    | "about"
                    | "tell"
                    | "some"
                    | "have"
                    | "has"
                    | "it"
                    | "like"
                    | "every"
                    | "over"
                    | "with"
            )
        })
        .collect::<Vec<_>>();
    (!keywords.is_empty()).then(|| keywords.join(" "))
}

fn guide_weight(entry: &Entry, terms: &BTreeSet<String>) -> f64 {
    let title = entry.title.to_lowercase();
    if [
        "references",
        "sources",
        "see also",
        "further reading",
        "bibliography",
        "decision cheat sheet",
        "common confusion points",
    ]
    .iter()
    .any(|label| {
        title == *label
            || title
                .strip_prefix(label)
                .is_some_and(|tail| tail.starts_with([' ', ':']))
    }) {
        0.12
    } else {
        let route = entry.url.split('#').next().unwrap_or(&entry.url);
        let route_words: BTreeSet<_> = tokenize(route).into_iter().collect();
        let guide_matches = terms.intersection(&route_words).count();
        1.0 + 0.15 * guide_matches as f64
    }
}

pub fn tokenize(text: &str) -> Vec<String> {
    text.split(|c: char| !c.is_alphanumeric())
        .filter(|s| !s.is_empty())
        .map(str::to_lowercase)
        .collect()
}

impl Index {
    /// Build deterministically in input order. Titles carry extra ranking weight.
    pub fn build(entries: Vec<Entry>) -> Self {
        Self::build_classified(entries.into_iter().map(|entry| (entry, String::new())))
    }

    pub fn build_classified(entries: impl IntoIterator<Item = (Entry, String)>) -> Self {
        let (entries, divisions): (Vec<_>, Vec<_>) = entries.into_iter().unzip();
        let divisions = if divisions.iter().all(String::is_empty) {
            Vec::new()
        } else {
            divisions
        };
        let mut terms: BTreeMap<String, Vec<Posting>> = BTreeMap::new();
        for (doc, entry) in entries.iter().enumerate() {
            let mut counts: BTreeMap<String, usize> = BTreeMap::new();
            let body = tokenize(&entry.text);
            let length = body.len().max(1) as f64;
            for term in body {
                *counts.entry(term).or_default() += 1;
            }
            let titles: BTreeSet<_> = tokenize(&entry.title).into_iter().collect();
            for term in &titles {
                counts.entry(term.clone()).or_default();
            }
            for (term, count) in counts {
                let tf = count as f64;
                let title_boost = if titles.contains(&term) { 4.0 } else { 0.0 };
                let weight = title_boost + tf / (tf + 0.5 + length / 500.0);
                terms.entry(term).or_default().push(Posting {
                    doc,
                    weight: (weight * 1000.0).round() as u32,
                });
            }
        }
        let n = entries.len() as f64;
        for postings in terms.values_mut() {
            let idf = (1.0 + (n + 0.5) / (postings.len() as f64 + 0.5)).ln();
            for posting in postings {
                posting.weight = (f64::from(posting.weight) * idf).round() as u32;
            }
        }
        Self {
            version: VERSION,
            entries,
            divisions,
            terms,
        }
    }

    pub fn to_json(&self) -> Result<String, serde_json::Error> {
        serde_json::to_string(self)
    }

    /// Validate schema and posting invariants before queries can dereference IDs.
    pub fn from_json(json: &str) -> Result<Self, String> {
        let index: Self = serde_json::from_str(json).map_err(|e| e.to_string())?;
        if index.version != VERSION {
            return Err("Unsupported search index version".into());
        }
        if (!index.divisions.is_empty() && index.divisions.len() != index.entries.len())
            || index.divisions.iter().any(|code| {
                !code.is_empty()
                    && (code.len() != 3
                        || !code.ends_with('0')
                        || !code.bytes().all(|b| b.is_ascii_digit()))
            })
        {
            return Err("Invalid search index Dewey divisions".into());
        }
        for postings in index.terms.values() {
            let mut previous = None;
            for p in postings {
                if p.doc >= index.entries.len() || previous.is_some_and(|id| id >= p.doc) {
                    return Err("Invalid search index posting".into());
                }
                previous = Some(p.doc);
            }
        }
        Ok(index)
    }

    pub fn len(&self) -> usize {
        self.entries.len()
    }
    pub fn is_empty(&self) -> bool {
        self.entries.is_empty()
    }
    pub fn sections(&self) -> Vec<&str> {
        self.entries
            .iter()
            .map(|e| e.section.as_str())
            .collect::<BTreeSet<_>>()
            .into_iter()
            .collect()
    }

    /// All distinct query words must match. No stemming, fuzzy or phrase syntax.
    /// Limit is clamped to 100; section is an exact optional module identifier.
    pub fn search(&self, query: &str, section: &str, limit: usize) -> Results<'_> {
        self.search_impl(query, section, "", limit, false, false)
            .results
    }

    pub fn search_dewey(
        &self,
        query: &str,
        section: &str,
        dewey: &str,
        limit: usize,
    ) -> DeweyResults<'_> {
        self.search_impl(query, section, dewey, limit, true, false)
    }

    pub fn browse_guides(
        &self,
        section: &str,
        dewey: &str,
        page: usize,
        size: usize,
    ) -> GuidePage<'_> {
        let mut divisions = BTreeMap::new();
        let mut guides = Vec::new();
        for (doc, entry) in self.entries.iter().enumerate() {
            if entry.url.contains('#') || (!section.is_empty() && entry.section != section) {
                continue;
            }
            let division = self.divisions.get(doc).map_or("", String::as_str);
            if !division.is_empty() {
                *divisions.entry(division).or_default() += 1;
            }
            if division.starts_with(dewey) {
                guides.push(entry);
            }
        }
        let total = guides.len();
        let size = size.clamp(1, MAX_RESULTS);
        let pages = total.div_ceil(size);
        let page = page.clamp(1, pages.max(1));
        guides.sort_by_cached_key(|entry| entry.title.to_lowercase());
        let hits = guides
            .into_iter()
            .skip((page - 1) * size)
            .take(size)
            .map(|entry| Hit { entry, score: 0.0 })
            .collect();
        GuidePage {
            matches: DeweyResults {
                results: Results { total, hits },
                divisions,
            },
            page,
            pages,
        }
    }

    pub fn search_learning(
        &self,
        query: &str,
        section: &str,
        dewey: &str,
        limit: usize,
    ) -> LearningResults<'_> {
        let question = (query.len() <= 512)
            .then(|| question_terms(query))
            .flatten();
        let keywords = question.as_deref().unwrap_or(query);
        let ranking_limit = if question.is_some() && limit > 0 {
            MAX_RESULTS
        } else {
            limit
        };
        let exact = self.search_impl(keywords, section, dewey, ranking_limit, true, true);
        let mut matches = if exact.results.total == 0 && question.is_some() {
            self.search_question(keywords, section, dewey, ranking_limit)
                .unwrap_or(exact)
        } else {
            exact
        };
        if question.is_some() {
            let terms = tokenize(keywords);
            if (2..=5).contains(&terms.len()) {
                let question_phrase: Vec<_> = tokenize(query)
                    .into_iter()
                    .take(1)
                    .chain(terms.iter().cloned())
                    .collect();
                for hit in &mut matches.results.hits {
                    if contains_topic_phrase(&hit.entry.title, &question_phrase)
                        || contains_topic_phrase(&hit.entry.text, &question_phrase)
                    {
                        hit.score += 42.0;
                    } else if contains_topic_phrase(&hit.entry.title, &terms) {
                        hit.score += 12.0;
                    } else if contains_topic_phrase(&hit.entry.text, &terms) {
                        hit.score += 9.0;
                    }
                }
                matches.results.hits.sort_unstable_by(hit_order);
            }
            matches.results.hits.truncate(limit.min(MAX_RESULTS));
        }
        LearningResults {
            matches,
            keywords: keywords.into(),
            question: question.is_some(),
        }
    }

    fn search_question(
        &self,
        keywords: &str,
        section: &str,
        dewey: &str,
        limit: usize,
    ) -> Option<DeweyResults<'_>> {
        let terms: BTreeSet<_> = tokenize(keywords).into_iter().collect();
        if terms.len() < 2 || terms.len() > MAX_QUERY_TOKENS {
            return None;
        }
        let mut lists: Vec<_> = terms
            .iter()
            .filter_map(|word| self.terms.get(word).map(|posts| (word, posts)))
            .collect();
        lists.sort_by_key(|(_, posts)| posts.len());
        let (anchor, anchor_posts) = lists.first()?;
        let mut scores = BTreeMap::<usize, (usize, f64)>::new();
        for posting in *anchor_posts {
            scores.insert(posting.doc, (1, f64::from(posting.weight) / 1000.0));
        }
        for (_, postings) in &lists[1..] {
            for posting in *postings {
                let weight = f64::from(posting.weight) / 1000.0;
                if let Some(row) = scores.get_mut(&posting.doc) {
                    row.0 += 1;
                    row.1 += weight;
                } else if terms.len() >= 4 {
                    scores.insert(posting.doc, (1, weight));
                }
            }
        }
        let minimum = terms.len().div_ceil(2).max(2);
        let mut divisions = BTreeMap::new();
        let mut results = Results {
            total: 0,
            hits: vec![],
        };
        for (doc, (matched, score)) in scores {
            let entry = &self.entries[doc];
            if !section.is_empty() && entry.section != section {
                continue;
            }
            let anchor_in_title = terms.len() == 3 && tokenize(&entry.title).contains(anchor);
            if matched < minimum && !anchor_in_title {
                continue;
            }
            let division = self.divisions.get(doc).map_or("", String::as_str);
            if !division.is_empty() {
                *divisions.entry(division).or_default() += 1;
            }
            if division.starts_with(dewey) {
                results.total += 1;
                // Reward covering more of the question as well as specific title matches.
                insert_hit(
                    &mut results.hits,
                    Hit {
                        entry,
                        score: score * matched as f64 * guide_weight(entry, &terms)
                            + if anchor_in_title { 12.0 } else { 0.0 },
                    },
                    limit,
                );
            }
        }
        Some(DeweyResults { results, divisions })
    }

    fn search_impl(
        &self,
        query: &str,
        section: &str,
        dewey: &str,
        limit: usize,
        facets: bool,
        learning: bool,
    ) -> DeweyResults<'_> {
        let empty = || DeweyResults {
            results: Results {
                total: 0,
                hits: vec![],
            },
            divisions: BTreeMap::new(),
        };
        if query.len() > 512 {
            return empty();
        }
        let tokens: BTreeSet<_> = tokenize(query).into_iter().collect();
        if tokens.is_empty() || tokens.len() > MAX_QUERY_TOKENS {
            return empty();
        }
        let mut lists = Vec::new();
        for token in &tokens {
            let Some(list) = self.terms.get(token) else {
                return empty();
            };
            lists.push(list);
        }
        lists.sort_by_key(|list| list.len());
        let mut hits = Vec::new();
        let mut total = 0;
        let mut divisions = BTreeMap::new();
        let limit = limit.min(MAX_RESULTS);
        for candidate in lists[0] {
            let entry = &self.entries[candidate.doc];
            if !section.is_empty() && entry.section != section {
                continue;
            }
            let mut score = f64::from(candidate.weight) / 1000.0;
            let mut matched = true;
            for list in &lists[1..] {
                match list.binary_search_by_key(&candidate.doc, |p| p.doc) {
                    Ok(i) => score += f64::from(list[i].weight) / 1000.0,
                    Err(_) => {
                        matched = false;
                        break;
                    }
                }
            }
            if matched {
                let division = self.divisions.get(candidate.doc).map_or("", String::as_str);
                if facets && !division.is_empty() {
                    *divisions.entry(division).or_default() += 1;
                }
                if !division.starts_with(dewey) {
                    continue;
                }
                total += 1;
                if limit == 0 {
                    continue;
                }
                if learning {
                    score *= guide_weight(entry, &tokens);
                }
                insert_hit(&mut hits, Hit { entry, score }, limit);
            }
        }
        DeweyResults {
            results: Results { total, hits },
            divisions,
        }
    }

    pub fn suggest(&self, query: &str, section: &str, dewey: &str) -> Option<String> {
        if query.len() > 512 {
            return None;
        }
        let words = tokenize(query);
        if words.len() > MAX_QUERY_TOKENS {
            return None;
        }
        let unknown: Vec<_> = words
            .iter()
            .enumerate()
            .filter(|(_, word)| !self.terms.contains_key(*word))
            .collect();
        if let [(position, word)] = unknown.as_slice() {
            let letters: Vec<_> = word.chars().collect();
            if (3..=32).contains(&letters.len()) {
                let mut candidates: Vec<_> = self
                    .terms
                    .iter()
                    .filter(|(term, _)| {
                        term.len().abs_diff(word.len()) <= 4 && one_edit(&letters, term)
                    })
                    .collect();
                candidates
                    .sort_by_key(|(term, postings)| (std::cmp::Reverse(postings.len()), *term));
                for (term, _) in candidates.into_iter().take(32) {
                    let mut corrected = words.clone();
                    corrected[*position].clone_from(term);
                    let corrected = corrected.join(" ");
                    if self
                        .search_impl(&corrected, section, dewey, 0, false, false)
                        .results
                        .total
                        > 0
                    {
                        return Some(corrected);
                    }
                }
            }
        }

        if words.len() >= 2 {
            return (0..words.len())
                .filter_map(|omit| {
                    let shorter = words
                        .iter()
                        .enumerate()
                        .filter(|(i, _)| *i != omit)
                        .map(|(_, word)| word.as_str())
                        .collect::<Vec<_>>()
                        .join(" ");
                    let count = self
                        .search_impl(&shorter, section, dewey, 0, false, false)
                        .results
                        .total;
                    (count > 0).then_some((count, shorter))
                })
                .min()
                .map(|(_, shorter)| shorter);
        }
        None
    }
}

fn contains_topic_phrase(text: &str, terms: &[String]) -> bool {
    let mut position = 0;
    for word in text
        .split(|character: char| !character.is_alphanumeric())
        .filter(|word| !word.is_empty())
    {
        let word = word.to_lowercase();
        if word == terms[position] {
            position += 1;
            if position == terms.len() {
                return true;
            }
        } else if !matches!(
            word.as_str(),
            "a" | "an"
                | "and"
                | "are"
                | "as"
                | "at"
                | "for"
                | "in"
                | "is"
                | "of"
                | "on"
                | "the"
                | "to"
                | "was"
                | "with"
                | "appears"
        ) {
            position = usize::from(word == terms[0]);
        }
    }
    false
}

fn hit_order(a: &Hit<'_>, b: &Hit<'_>) -> std::cmp::Ordering {
    b.score
        .total_cmp(&a.score)
        .then_with(|| a.entry.url.cmp(&b.entry.url))
}

fn insert_hit<'a>(hits: &mut Vec<Hit<'a>>, hit: Hit<'a>, limit: usize) {
    let limit = limit.min(MAX_RESULTS);
    if limit == 0 {
        return;
    }
    let at = hits
        .binary_search_by(|existing| hit_order(existing, &hit))
        .unwrap_or_else(|at| at);
    if at < limit {
        hits.insert(at, hit);
        hits.truncate(limit);
    }
}

fn one_edit(source: &[char], candidate: &str) -> bool {
    let target: Vec<_> = candidate.chars().collect();
    let a = source
        .iter()
        .zip(&target)
        .take_while(|(a, b)| a == b)
        .count();
    match (&source[a..], &target[a..]) {
        ([x, y, rest @ ..], [z, w, tail @ ..]) if x == w && y == z && rest == tail => true,
        ([_, rest @ ..], [_, tail @ ..]) if rest == tail => true,
        ([_, rest @ ..], tail) if rest == tail => true,
        (tail, [_, rest @ ..]) => rest == tail,
        _ => false,
    }
}

#[cfg(feature = "wasm")]
mod browser {
    use super::{BTreeMap, Index};
    use wasm_bindgen::prelude::*;

    #[wasm_bindgen]
    pub struct SearchIndex {
        inner: Index,
    }

    #[wasm_bindgen]
    impl SearchIndex {
        #[wasm_bindgen(constructor)]
        pub fn new(json: &str) -> Result<SearchIndex, JsValue> {
            Ok(Self {
                inner: Index::from_json(json).map_err(|e| JsValue::from_str(&e))?,
            })
        }
        pub fn count(&self) -> usize {
            self.inner.len()
        }
        pub fn guide_titles(&self) -> String {
            let titles: BTreeMap<_, _> = self
                .inner
                .entries
                .iter()
                .filter(|entry| !entry.url.contains('#'))
                .map(|entry| (&entry.url, &entry.title))
                .collect();
            serde_json::to_string(&titles).expect("string serialization")
        }
        pub fn sections(&self) -> String {
            serde_json::to_string(&self.inner.sections()).expect("string serialization")
        }
        pub fn search(&self, query: &str, section: &str, limit: usize) -> String {
            serde_json::to_string(&self.inner.search(query, section, limit)).expect("finite scores")
        }
        pub fn search_dewey(
            &self,
            query: &str,
            section: &str,
            dewey: &str,
            limit: usize,
        ) -> String {
            serde_json::to_string(&self.inner.search_dewey(query, section, dewey, limit))
                .expect("finite scores")
        }
        pub fn browse_guides(
            &self,
            section: &str,
            dewey: &str,
            page: usize,
            size: usize,
        ) -> String {
            serde_json::to_string(&self.inner.browse_guides(section, dewey, page, size))
                .expect("guide serialization")
        }
        pub fn search_learning(
            &self,
            query: &str,
            section: &str,
            dewey: &str,
            limit: usize,
        ) -> String {
            serde_json::to_string(&self.inner.search_learning(query, section, dewey, limit))
                .expect("finite scores")
        }
        pub fn suggest(&self, query: &str, section: &str, dewey: &str) -> Option<String> {
            self.inner.suggest(query, section, dewey)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn dewey_counts_and_suggestions_respect_the_module() {
        let index = Index::build_classified([
            (
                entry("Ocean current", "circulation", "ocean", "a/"),
                "550".into(),
            ),
            (
                entry("Ocean history", "navigation", "ocean", "b/"),
                "910".into(),
            ),
            (
                entry("Ocean travel", "exploration", "travel", "c/"),
                "910".into(),
            ),
        ]);
        let index = Index::from_json(&index.to_json().unwrap()).unwrap();
        let report = index.search_dewey("ocean", "ocean", "5", 20);
        assert_eq!(report.results.total, 1);
        assert_eq!(report.divisions, BTreeMap::from([("550", 1), ("910", 1)]));
        assert_eq!(index.search_dewey("ocean", "", "910", 20).results.total, 2);
        assert_eq!(
            index.suggest("ocean curent", "", "550").as_deref(),
            Some("ocean current")
        );
        assert_eq!(
            index.suggest("ocean navigation", "", "550").as_deref(),
            Some("ocean")
        );
        assert_eq!(index.suggest("curent", "", "910"), None);
    }

    #[test]
    fn learning_search_uses_keywords_and_prefers_content_headings() {
        let index = Index::build_classified([
            (
                entry("References", "sky blue scattering", "science", "a/"),
                "530".into(),
            ),
            (
                entry(
                    "Why the sky is blue",
                    "light scattering in air",
                    "science",
                    "b/",
                ),
                "530".into(),
            ),
            (
                entry("Sky blue fabric", "pigments", "arts", "c/"),
                "740".into(),
            ),
        ]);
        let exact = index.search("why is the sky blue", "science", 10);
        assert_eq!(exact.total, 1);
        let result =
            index.search_learning("why is the sky blue every afternoon", "science", "5", 10);
        assert_eq!(result.keywords, "sky blue afternoon");
        assert_eq!(result.matches.results.total, 2);
        assert_eq!(result.matches.results.hits[0].entry.url, "b/");
        assert_eq!(result.matches.divisions, BTreeMap::from([("530", 2)]));
        let short = index.search_learning("sky blue", "", "7", 10);
        assert_eq!(short.matches.results.hits[0].entry.url, "c/");
    }

    #[test]
    fn browse_filters_guide_pages_and_clamps_navigation() {
        let index = Index::build_classified([
            (
                entry("Zinc", "", "chemistry", "chemistry/zinc/"),
                "540".into(),
            ),
            (
                entry("Zinc section", "", "chemistry", "chemistry/zinc/#sources"),
                "540".into(),
            ),
            (
                entry("aluminum", "", "chemistry", "chemistry/aluminum/"),
                "540".into(),
            ),
            (
                entry("Atoms", "", "physics", "physics/atoms/"),
                "530".into(),
            ),
        ]);
        let first = index.browse_guides("chemistry", "5", 1, 1);
        assert_eq!(first.matches.results.total, 2);
        assert_eq!(first.matches.results.hits[0].entry.title, "aluminum");
        assert_eq!(first.matches.divisions, BTreeMap::from([("540", 2)]));
        let last = index.browse_guides("chemistry", "540", usize::MAX, 1);
        assert_eq!((last.page, last.pages), (2, 2));
        assert_eq!(last.matches.results.hits[0].entry.title, "Zinc");
    }

    fn entry(title: &str, text: &str, section: &str, url: &str) -> Entry {
        Entry {
            title: title.into(),
            text: text.into(),
            section: section.into(),
            url: url.into(),
        }
    }
    fn index() -> Index {
        Index::build(vec![
            entry(
                "Rust ownership",
                "Memory safety through ownership and borrowing",
                "computing",
                "computing/ownership/",
            ),
            entry(
                "Languages",
                "Rust and memory safety",
                "languages",
                "languages/rust/",
            ),
            entry(
                "Ocean currents",
                "Water circulation and climate",
                "earth",
                "earth/ocean/",
            ),
        ])
    }
    #[test]
    fn ranks_title_above_body() {
        let i = index();
        let r = i.search("rust", "", 10);
        assert_eq!(r.total, 2);
        assert_eq!(r.hits[0].entry.title, "Rust ownership");
    }
    #[test]
    fn intersects_and_deduplicates() {
        let i = index();
        assert_eq!(i.search("rust ownership", "", 10).total, 1);
        assert_eq!(i.search("rust ocean", "", 10).total, 0);
        assert_eq!(
            i.search("rust rust", "", 10).hits[0].score,
            i.search("rust", "", 10).hits[0].score
        );
    }
    #[test]
    fn filters_and_limits_without_losing_total() {
        let i = index();
        assert_eq!(i.search("rust", "languages", 10).total, 1);
        let r = i.search("rust", "", 1);
        assert_eq!(r.total, 2);
        assert_eq!(r.hits.len(), 1);
        assert_eq!(i.search("rust", "", 0).total, 2);
        assert!(i.search("rust", "", 0).hits.is_empty());
    }
    #[test]
    fn empty_unknown_and_unicode() {
        let i = index();
        for q in ["", "!?", "unknown", &"r".repeat(513)] {
            assert_eq!(i.search(q, "", 10).total, 0);
        }
        let i = Index::build(vec![entry("ÉCOLOGIE", "植物 écologie", "life", "life/")]);
        assert_eq!(i.search("Écologie", "", 10).total, 1);
        assert_eq!(i.search("植物", "", 10).total, 1);
    }
    #[test]
    fn roundtrip_and_reject_corruption() {
        let json = index().to_json().unwrap();
        assert_eq!(
            Index::from_json(&json)
                .unwrap()
                .search("rust", "", 10)
                .total,
            2
        );
        assert!(Index::from_json(&json.replace("\"version\":1", "\"version\":2")).is_err());
        let mut corrupted: serde_json::Value = serde_json::from_str(&json).unwrap();
        corrupted["terms"]["rust"][0][0] = 999.into();
        assert!(Index::from_json(&corrupted.to_string()).is_err());
        assert!(Index::from_json("{}").is_err());
    }

    #[test]
    fn top_k_is_bounded_and_ties_are_deterministic() {
        let entries = (0..150)
            .rev()
            .map(|i| entry("Same", "same", "test", &format!("test/{i:03}/")))
            .collect();
        let index = Index::build(entries);
        let result = index.search("same", "", 1000);
        assert_eq!(result.total, 150);
        assert_eq!(result.hits.len(), 100);
        assert_eq!(result.hits[0].entry.url, "test/000/");
        assert_eq!(result.hits[99].entry.url, "test/099/");
    }

    #[test]
    fn rejects_duplicate_postings_and_excess_query_terms() {
        let mut json: serde_json::Value =
            serde_json::from_str(&index().to_json().unwrap()).unwrap();
        json["terms"]["rust"][1][0] = 0.into();
        assert!(Index::from_json(&json.to_string()).is_err());
        let query = (0..17)
            .map(|i| format!("term{i}"))
            .collect::<Vec<_>>()
            .join(" ");
        assert_eq!(index().search(&query, "", 10).total, 0);
    }
}
