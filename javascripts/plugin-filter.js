(function () {
  "use strict";

  // Lowercase and strip accents, so "wahrung" finds "Währung".
  function normalize(text) {
    return text.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function init() {
    var directory = document.querySelector("[data-plugin-directory]");
    if (!directory || directory.hasAttribute("data-ready")) return;
    directory.setAttribute("data-ready", "");

    var input = directory.querySelector("[data-filter-input]");
    var chips = Array.prototype.slice.call(directory.querySelectorAll("[data-filter-category]"));
    var plugins = Array.prototype.slice.call(directory.querySelectorAll("[data-plugin]"));
    var sections = Array.prototype.slice.call(directory.querySelectorAll("[data-category-section]"));
    var status = directory.querySelector("[data-filter-status]");
    var empty = directory.querySelector("[data-filter-empty]");
    var fulltextLink = directory.querySelector("[data-fulltext-link]");
    var resetButton = directory.querySelector("[data-filter-reset]");
    var total = plugins.length;
    var categoryIds = chips.map(function (chip) { return chip.getAttribute("data-filter-category"); });

    plugins.forEach(function (plugin) {
      plugin.searchText = normalize(plugin.getAttribute("data-search"));
    });

    var params = new URLSearchParams(window.location.search);
    var state = {
      term: params.get("filter") || "",
      category: categoryIds.indexOf(params.get("category")) > 0 ? params.get("category") : "all"
    };
    input.value = state.term;

    function updateUrl() {
      var url = new URL(window.location.href);
      if (state.term.trim()) url.searchParams.set("filter", state.term.trim());
      else url.searchParams.delete("filter");
      if (state.category !== "all") url.searchParams.set("category", state.category);
      else url.searchParams.delete("category");
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    }

    function apply() {
      var words = normalize(state.term).split(/\s+/).filter(Boolean);
      var visible = 0;

      plugins.forEach(function (plugin) {
        var inCategory = state.category === "all" || plugin.getAttribute("data-category") === state.category;
        var matches = inCategory && words.every(function (word) {
          return plugin.searchText.indexOf(word) !== -1;
        });
        plugin.hidden = !matches;
        if (matches) visible++;
      });

      sections.forEach(function (section) {
        section.hidden = !section.querySelector("[data-plugin]:not([hidden])");
      });

      chips.forEach(function (chip) {
        chip.setAttribute("aria-pressed", String(chip.getAttribute("data-filter-category") === state.category));
      });

      var filtered = visible !== total;
      status.textContent = (filtered
        ? directory.getAttribute("data-text-count-filtered")
        : directory.getAttribute("data-text-count-all"))
        .replace("{count}", visible)
        .replace("{total}", total);

      empty.hidden = visible > 0;
      if (visible === 0) {
        var query = state.term.trim();
        fulltextLink.hidden = !query;
        fulltextLink.href = "./?q=" + encodeURIComponent(query);
        fulltextLink.textContent = fulltextLink.getAttribute("data-text-template").replace("{query}", query);
      }

      updateUrl();
    }

    input.addEventListener("input", function () {
      state.term = input.value;
      apply();
    });

    input.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && input.value) {
        event.stopPropagation();
        input.value = "";
        state.term = "";
        apply();
      }
    });

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        state.category = chip.getAttribute("data-filter-category");
        apply();
      });
    });

    resetButton.addEventListener("click", function () {
      state.term = "";
      state.category = "all";
      input.value = "";
      apply();
      input.focus();
    });

    if (state.term || state.category !== "all") apply();
  }

  // Material exposes document$ and re-emits it on instant navigation.
  if (typeof window.document$ !== "undefined") {
    window.document$.subscribe(init);
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
