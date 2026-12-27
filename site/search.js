// Search on the start page. Results are built with textContent, never as HTML.
(async () => {
  const el = (id) => document.getElementById(id);
  const box = el("search"), q = el("q"), c = el("c"), k = el("k"), count = el("count"), hits = el("hits");
  const LIMIT = 50;
  // Same folding as fold() in scripts/render.py, so that "Orsted" finds "Ørsted".
  const LETTERS = { "ø": "o", "ł": "l", "đ": "d", "ð": "d", "æ": "ae", "œ": "oe", "ß": "ss", "þ": "th", "ı": "i" };
  const fold = (s) => s.toLowerCase().replace(/[øłđðæœßþı]/g, (x) => LETTERS[x]).normalize("NFKD").replace(/\p{M}/gu, "");
  const TYPES = { "bug-bounty": "bug bounty", policy: "policy", "contact-only": "contact" };

  let data;
  try {
    const response = await fetch("search.json");
    if (!response.ok) return;
    data = await response.json();
  } catch {
    return; // The country list and the A to Z page still work.
  }
  box.hidden = false;

  const show = () => {
    const words = fold(q.value).split(/\s+/).filter(Boolean);
    hits.replaceChildren();
    if (!words.length && !c.value && !k.value) {
      count.textContent = "Type a name, or pick a country or type.";
      return;
    }
    const found = data.entries.filter(([, name, code, type, pays]) =>
      words.every((w) => name.includes(w)) && (!c.value || code === c.value) &&
      (!k.value || (k.value === "pay" ? pays : type === k.value)));
    if (words.length) found.sort((x, y) => y[1].startsWith(words[0]) - x[1].startsWith(words[0]));
    count.textContent = found.length
      ? `${found.length} found` + (found.length > LIMIT ? `. The first ${LIMIT} are shown.` : "")
      : "Nothing found. Look for /.well-known/security.txt on the organization's own domain.";
    for (const [label, , code, type, pays, status, id] of found.slice(0, LIMIT)) {
      const li = document.createElement("li"), link = document.createElement("a"), info = document.createElement("span");
      link.href = `${data.paths[code]}#${id}`;
      link.textContent = label;
      info.textContent = [data.names[code], TYPES[type], pays && "pays", status && `status ${status}`].filter(Boolean).join(", ");
      li.append(link, " ", info);
      hits.append(li);
    }
  };
  for (const input of [q, c, k]) input.addEventListener("input", show);
  show();
})();
