/* VARTA company-name fuzzy search.
 * Uses public company names only. Similarity is discovery assistance,
 * never proof of legal identity, listing, share ownership or entitlement.
 */
(function () {
  "use strict";
  const input = document.getElementById("fsFuzzyQuery");
  const list = document.getElementById("fsFuzzyResults");
  const status = document.getElementById("fsFuzzyStatus");
  if (!input || !list || !status) return;

  let companies = [];
  function normalize(value) {
    return String(value || "").normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
      .toLowerCase().replace(/&/g, " and ").replace(/[^a-z0-9]+/g, " ")
      .trim().replace(/\s+/g, " ");
  }
  function levenshtein(a, b) {
    const previous = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
      let diagonal = previous[0];
      previous[0] = i;
      for (let j = 1; j <= b.length; j++) {
        const above = previous[j];
        previous[j] = Math.min(
          previous[j] + 1,
          previous[j - 1] + 1,
          diagonal + (a[i - 1] === b[j - 1] ? 0 : 1)
        );
        diagonal = above;
      }
    }
    return previous[b.length];
  }
  function similarity(query, candidate) {
    if (!query || query === candidate) return query ? 100 : 0;
    if (candidate.includes(query) || query.includes(candidate)) return 94;
    const qTokens = query.split(" ").filter(Boolean);
    const cTokens = candidate.split(" ").filter(Boolean);
    let matched = 0;
    for (const token of qTokens) {
      if (cTokens.some(word => word === token ||
          (token.length > 2 && (word.startsWith(token) || levenshtein(token, word) <= 1)))) matched++;
    }
    const tokenScore = 100 * matched / Math.max(1, qTokens.length);
    const editScore = 100 * (1 - levenshtein(query, candidate) /
      Math.max(query.length, candidate.length, 1));
    return Math.round(Math.max(tokenScore * 0.72 + editScore * 0.28, editScore * 0.85));
  }
  function parseCSV(text) {
    const rows = [];
    let row = [], field = "", quoted = false;
    for (let i = 0; i < text.length; i++) {
      const ch = text[i], next = text[i + 1];
      if (quoted) {
        if (ch === '"' && next === '"') { field += '"'; i++; }
        else if (ch === '"') quoted = false;
        else field += ch;
      } else if (ch === '"') quoted = true;
      else if (ch === ",") { row.push(field); field = ""; }
      else if (ch === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
      else if (ch !== "\r") field += ch;
    }
    if (field.length || row.length) { row.push(field); rows.push(row); }
    return rows;
  }
  function render() {
    const query = normalize(input.value);
    list.replaceChildren();
    if (!query) {
      status.textContent = companies.length + " company names loaded. Enter a spelling to search.";
      return;
    }
    const hits = companies.map(company => ({
      ...company, score: similarity(query, normalize(company.name))
    })).filter(item => item.score >= 35)
      .sort((a, b) => b.score - a.score || a.name.localeCompare(b.name)).slice(0, 12);
    if (!hits.length) {
      status.textContent = "No close match in this 70-company starter cohort. This is not a search of all Indian issuers.";
      return;
    }
    status.textContent = hits.length + " possible matches. Similarity scores are not legal identity verification.";
    for (const item of hits) {
      const li = document.createElement("li");
      const strong = document.createElement("strong");
      const note = document.createElement("small");
      strong.textContent = item.name + " (" + item.id + ")";
      note.textContent = " — " + item.score + "% text similarity; verify CIN, former names, ISIN and official records.";
      li.append(strong, note);
      list.append(li);
    }
  }
  fetch("data/forgotten-shareholders/sebi-vanishing-notice-1999.csv")
    .then(response => { if (!response.ok) throw new Error("Dataset request failed"); return response.text(); })
    .then(text => {
      const rows = parseCSV(text);
      const header = rows.shift() || [];
      const idIndex = header.indexOf("varta_id");
      const nameIndex = header.indexOf("company_name_as_published");
      companies = rows.filter(row => row[idIndex] && row[nameIndex])
        .map(row => ({ id: row[idIndex], name: row[nameIndex] }));
      status.textContent = companies.length + " company names loaded from the SEBI 14-Sep-1999 notice cohort.";
      render();
    })
    .catch(() => { status.textContent = "Company dataset unavailable. Use the original cohort CSV link."; });
  input.addEventListener("input", render);
})();