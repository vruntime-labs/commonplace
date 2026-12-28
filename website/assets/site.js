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

const copyStatus = document.createElement("span");
copyStatus.className = "copy-status";
copyStatus.setAttribute("role", "status");
copyStatus.setAttribute("aria-live", "polite");
copyStatus.hidden = true;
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
  const button = event.target.closest?.("[data-copy]");
  if (!button || button.disabled) return;
  const original = button.textContent;
  button.disabled = true;
  try {
    await copyText(button.dataset.copy || "");
    button.textContent = "Copied";
    copyStatus.textContent = "Copied to clipboard.";
    copyStatus.hidden = false;
  } catch {
    button.textContent = "Copy unavailable";
    copyStatus.textContent = "Clipboard access is unavailable in this browser.";
    copyStatus.hidden = false;
  } finally {
    window.setTimeout(() => {
      button.textContent = original;
      button.disabled = false;
      copyStatus.hidden = true;
    }, 1800);
  }
});

const filterRoot = document.querySelector("[data-resource-filters]");
if (filterRoot) {
  const cards = [...filterRoot.querySelectorAll("[data-resource-card]")];
  const search = filterRoot.querySelector("[data-index-search]");
  const count = filterRoot.querySelector("[data-filter-count]");
  const empty = filterRoot.querySelector("[data-filter-empty]");
  const params = new URLSearchParams(window.location.search);
  const slug = (value) => (value || "").toLowerCase().trim().replace(/&/g, "and").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const selected = {
    category: slug(params.get("category")),
    origin: slug(params.get("origin")),
  };

  if (search) search.value = params.get("q") || "";

  const updateUrl = () => {
    const next = new URLSearchParams();
    const query = search?.value.trim() || "";
    if (query) next.set("q", query);
    if (selected.category) next.set("category", selected.category);
    if (selected.origin) next.set("origin", selected.origin);
    const suffix = next.toString();
    window.history.replaceState({}, "", suffix ? `${window.location.pathname}?${suffix}` : window.location.pathname);
  };

  const applyFilters = () => {
    let visible = 0;
    cards.forEach((card) => {
      const categories = (card.dataset.category || "").split(/\s+/);
      const matchesCategory = !selected.category || categories.includes(selected.category);
      const matchesOrigin = !selected.origin || card.dataset.origin === selected.origin;
      const query = (search?.value || "").trim().toLocaleLowerCase();
      const matchesQuery = !query || card.textContent.toLocaleLowerCase().includes(query);
      const match = matchesCategory && matchesOrigin && matchesQuery;
      card.hidden = !match;
      if (match) visible += 1;
    });

    filterRoot.querySelectorAll("[data-filter]").forEach((button) => {
      const active = selected[button.dataset.filter] === (button.dataset.value || "");
      button.setAttribute("aria-pressed", String(active));
    });
    if (count) count.textContent = `Showing ${visible} of ${cards.length} entries`;
    if (empty) empty.hidden = visible !== 0;
    updateUrl();
  };

  filterRoot.addEventListener("click", (event) => {
    const button = event.target.closest?.("[data-filter]");
    if (!button || !filterRoot.contains(button)) return;
    selected[button.dataset.filter] = button.dataset.value || "";
    applyFilters();
  });
  search?.addEventListener("input", applyFilters);
  filterRoot.querySelector("[data-filter-reset]")?.addEventListener("click", () => {
    selected.category = "";
    selected.origin = "";
    if (search) search.value = "";
    applyFilters();
  });
  applyFilters();
}

const featureTabs = [...document.querySelectorAll("[data-feature-tab]")];
if (featureTabs.length) {
  const panel = document.querySelector("#featured-entry");
  const title = panel?.querySelector("[data-feature-title]");
  const description = panel?.querySelector("[data-feature-description]");
  const source = panel?.querySelector("[data-feature-source]");
  const unknown = panel?.querySelector("[data-feature-unknown]");
  const link = panel?.querySelector("[data-feature-link]");

  const activateFeature = (tab, moveFocus = false) => {
    if (!panel || !title || !description || !source || !unknown || !link) return;
    featureTabs.forEach((item) => {
      const active = item === tab;
      item.classList.toggle("selected", active);
      item.setAttribute("aria-selected", String(active));
      item.tabIndex = active ? 0 : -1;
    });
    title.textContent = tab.dataset.title || "";
    description.textContent = tab.dataset.description || "";
    source.textContent = tab.dataset.source || "";
    unknown.textContent = tab.dataset.unknown || "";
    link.href = tab.dataset.href || "#index";
    panel.setAttribute("aria-labelledby", tab.id);
    if (moveFocus) tab.focus();
  };

  featureTabs.forEach((tab, index) => {
    tab.addEventListener("click", () => activateFeature(tab));
    tab.addEventListener("keydown", (event) => {
      let nextIndex = index;
      if (event.key === "ArrowRight") nextIndex = (index + 1) % featureTabs.length;
      else if (event.key === "ArrowLeft") nextIndex = (index - 1 + featureTabs.length) % featureTabs.length;
      else if (event.key === "Home") nextIndex = 0;
      else if (event.key === "End") nextIndex = featureTabs.length - 1;
      else return;
      event.preventDefault();
      activateFeature(featureTabs[nextIndex], true);
    });
  });
  const initial = featureTabs.find((tab) => tab.getAttribute("aria-selected") === "true") || featureTabs[0];
  activateFeature(initial);
}
