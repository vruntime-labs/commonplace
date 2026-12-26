import { createInkTheme, bindToggle } from "./inkbleed.js";

const toggle = document.querySelector("[data-theme-toggle]");
const theme = createInkTheme({
  storageKey: "commonplace-theme",
  duration: 1400,
  roughness: 0.55,
  onChange(value) {
    if (!toggle) return;
    const next = value === "dark" ? "light" : "dark";
    toggle.textContent = next === "dark" ? "Dark theme" : "Light theme";
    toggle.setAttribute("aria-label", `Switch to ${next} theme`);
    toggle.setAttribute("aria-pressed", String(value === "dark"));
  },
});
if (toggle) bindToggle(toggle, theme);

document.querySelectorAll("[data-year]").forEach((node) => {
  node.textContent = String(new Date().getFullYear());
});

const data = [
  ["Prompts","Discover","Instructions for coding, debugging, research, and design work.","prompt instructions coding debugging research design","/commonplace/discover/#prompts"],
  ["Skills","Discover","Task-specific capabilities for compatible AI tools.","skills agent capabilities workflows","/commonplace/discover/#skills"],
  ["MCP servers","Discover","Connections between AI clients, tools, and data.","mcp servers model context protocol integrations","/commonplace/discover/#mcp"],
  ["Developer tools","Discover","Software, IDEs, extensions, APIs, and utilities.","developer tools software ide extensions apis","/commonplace/discover/#tools"],
  ["Rules & configurations","Discover","Project instructions, editor rules, and coding conventions.","rules configurations agents claude gemini cursor","/commonplace/discover/#rules"],
  ["Start Here","Learn","Orientation for people new to software development.","start beginner getting started","/commonplace/learn/#start-here"],
  ["Developer Fundamentals","Learn","Programming, web basics, Git, command line, files, and debugging.","fundamentals programming html css javascript git github","/commonplace/learn/#developer-fundamentals"],
  ["AI Engineering","Learn","Models, APIs, context, agents, retrieval, evaluation, and reliability.","ai engineering models apis agents retrieval","/commonplace/learn/#ai-engineering"],
  ["Secure Development","Learn","Secure coding, secrets, validation, dependencies, and AI code risks.","security secure coding secrets validation","/commonplace/learn/#secure-development"],
  ["Software Architecture","Learn","Application structure, APIs, databases, trade-offs, and technical debt.","architecture software design systems database","/commonplace/learn/#software-architecture"],
  ["SEO & Website Growth","Learn","Indexing, structured data, performance, Search Console, and content.","seo website search indexing performance","/commonplace/learn/#seo-website-growth"],
  ["GEO & AI Search Visibility","Learn","Crawlability, attribution, useful content, retrieval, and measurement.","geo ai search visibility llm citation","/commonplace/learn/#geo-ai-search-visibility"],
  ["UI/UX & Accessibility","Learn","Responsive design, semantics, keyboard access, and inclusive testing.","ui ux accessibility responsive wcag keyboard","/commonplace/learn/#ui-ux-accessibility"],
  ["Testing & QA","Learn","Unit, integration, browser, API, regression testing, and debugging.","testing qa unit integration browser api","/commonplace/learn/#testing-qa"],
  ["Deployment & Infrastructure","Learn","Hosting, domains, DNS, CI/CD, configuration, and operations.","deployment hosting domains dns ci cd","/commonplace/learn/#deployment-infrastructure"],
  ["Legal Awareness","Learn","Copyright, licences, attribution, privacy, terms, and responsible use.","legal copyright licence attribution privacy","/commonplace/learn/#legal-awareness"],
];

const form = document.querySelector("#search-form");
const input = document.querySelector("#q");
const output = document.querySelector("#search-results");
form?.addEventListener("submit", (event) => {
  event.preventDefault();
  const query = input.value.trim().toLowerCase();
  output.hidden = false;
  if (!query) {
    output.innerHTML = '<p class="hint">Enter a search term.</p>';
    return;
  }
  const terms = query.split(/\s+/);
  const matches = data.filter((entry) => terms.every((term) => entry.join(" ").toLowerCase().includes(term)));
  output.innerHTML = matches.length
    ? matches.map((entry) => `<a class="result" href="${entry[4]}"><small>${entry[1]}</small><strong>${entry[0]}</strong><p>${entry[2]}</p><span class="arrow">↗</span></a>`).join("")
    : '<p class="hint">No matching category or subject. Browse Discover and Learn directly. Resource-level search will expand as reviewed entries are published.</p>';
  output.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"nearest"});
});


document.querySelectorAll("[data-query]").forEach((button) => {
  button.addEventListener("click", () => {
    if (!input || !form) return;
    input.value = button.dataset.query || "";
    if (typeof form.requestSubmit === "function") form.requestSubmit();
    else form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  });
});


const copyStatus = document.createElement("span");
copyStatus.className = "copy-status";
copyStatus.setAttribute("role", "status");
copyStatus.setAttribute("aria-live", "polite");
document.body.append(copyStatus);

async function copyText(value) {
  if (navigator.clipboard?.writeText && window.isSecureContext) {
    await navigator.clipboard.writeText(value);
    return;
  }
  const field = document.createElement("textarea");
  field.value = value;
  field.setAttribute("readonly", "");
  field.style.position = "fixed";
  field.style.opacity = "0";
  document.body.append(field);
  field.select();
  const copied = document.execCommand("copy");
  field.remove();
  if (!copied) throw new Error("Clipboard copy was not available.");
}

document.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-copy]");
  if (!button) return;
  const original = button.textContent;
  button.disabled = true;
  try {
    await copyText(button.dataset.copy || "");
    button.textContent = "Copied";
    copyStatus.textContent = "Copied to clipboard.";
  } catch {
    button.textContent = "Copy unavailable";
    copyStatus.textContent = "Clipboard access is unavailable in this browser.";
  } finally {
    window.setTimeout(() => {
      button.textContent = original;
      button.disabled = false;
    }, 1800);
  }
});

const filterRoot = document.querySelector("[data-resource-filters]");
if (filterRoot) {
  const cards = [...document.querySelectorAll("[data-resource-card]")];
  const controls = [...filterRoot.querySelectorAll("[data-filter]")];
  const count = document.querySelector("[data-filter-count]");
  const empty = document.querySelector("[data-filter-empty]");
  const params = new URLSearchParams(window.location.search);

  controls.forEach((control) => {
    control.value = params.get(control.dataset.filter) || "";
  });

  const applyFilters = () => {
    const selected = Object.fromEntries(controls.map((control) => [control.dataset.filter, control.value]));
    let visible = 0;
    cards.forEach((card) => {
      const match = Object.entries(selected).every(([key, value]) => !value || (key === "category" ? (card.dataset.category || "").split(/\\s+/).includes(value) : card.dataset[key] === value));
      card.hidden = !match;
      if (match) visible += 1;
    });
    if (count) count.textContent = `Showing ${visible} of ${cards.length} entries`;
    if (empty) empty.hidden = visible !== 0;
    const next = new URLSearchParams();
    Object.entries(selected).forEach(([key, value]) => { if (value) next.set(key, value); });
    const query = next.toString();
    window.history.replaceState({}, "", query ? `${window.location.pathname}?${query}` : window.location.pathname);
  };

  controls.forEach((control) => control.addEventListener("change", applyFilters));
  filterRoot.querySelector("[data-filter-reset]")?.addEventListener("click", () => {
    controls.forEach((control) => { control.value = ""; });
    applyFilters();
  });
  applyFilters();
}
