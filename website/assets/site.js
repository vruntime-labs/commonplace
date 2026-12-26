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
  ["Individual Agent Skills Index","Discover","Search 1,377 attributed skill entries from linked repositories and curated directories.","agent skills SKILL.md claude codex gemini cursor design superpowers","/commonplace/skills/"],
  ["VoltAgent Agent Skills","Discover","A curated multi-vendor directory of 1,800+ agent skills.","voltagent claude code skills agents codex gemini cursor copilot","/commonplace/discover/#voltagent-skills"],
  ["DESIGN.md catalogue","Discover","A catalogue of design-system analyses for AI coding assistants.","getdesign design md design systems typography spacing components","/commonplace/discover/#design-md-catalog"],
  ["DESIGN.md Pro","Discover","A website-building product with editable designs and publishing.","getdesign design md pro website builder design reference","/commonplace/discover/#design-md-pro"],
  ["wshobson Agents","Discover","A multi-harness collection of plugins, agents, skills and commands.","wshobson agents plugins skills commands codex cursor opencode","/commonplace/discover/#wshobson-agents"],
  ["Alireza Rezvani Claude Skills","Discover","Skills for engineering, product, marketing, compliance and finance.","alireza rezvani claude skills plugins engineering product marketing","/commonplace/discover/#alirezarezvani-skills"],
  ["Awesome Claude Skills","Discover","A curated directory of Claude skills, resources and tools.","travisvn awesome claude skills directory resources","/commonplace/discover/#travisvn-awesome-skills"],
  ["Skill Seekers","Discover","Convert documentation and repositories into skills and RAG assets.","skill seekers scraper documentation github repositories rag","/commonplace/discover/#skill-seekers"],
  ["Orchestra AI Research Skills","Discover","A research engineering skills library spanning the AI research lifecycle.","orchestra research skills fine tuning training evaluation inference agents","/commonplace/discover/#orchestra-research-skills"],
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
