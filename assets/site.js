/* Farzana Foundation progressive enhancement.
   Content stays readable with JavaScript off. Theme choice persists. */
(function () {
  "use strict";

  var root = document.documentElement;

  /* Theme toggle */
  var toggle = document.querySelector("[data-theme-toggle]");
  function syncToggle() {
    if (!toggle) return;
    var dark = root.getAttribute("data-theme") === "dark";
    toggle.setAttribute("aria-pressed", dark ? "true" : "false");
    var label = toggle.querySelector(".toggle-label");
    if (label) label.textContent = dark ? "Light" : "Dark";
    toggle.setAttribute(
      "aria-label",
      dark ? "Switch to light theme" : "Switch to dark theme"
    );
  }
  syncToggle();
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next =
        root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("farzana-foundation-theme", next);
      } catch (error) {
        /* Storage can be unavailable. Theme still applies for this page. */
      }
      syncToggle();
    });
  }

  /* Mobile navigation */
  var navToggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-main-nav]");
  if (navToggle && nav) {
    navToggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        nav.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* Card filters on programmes and events pages */
  document.querySelectorAll("[data-filter-group]").forEach(function (group) {
    group.hidden = false;
    var buttons = group.querySelectorAll("[data-filter]");
    var targetId = group.getAttribute("data-filter-group");
    var list = document.getElementById(targetId);
    if (!list || !buttons.length) return;
    var items = list.querySelectorAll("[data-category]");
    var status = group.querySelector("[data-filter-status]");
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        var value = button.getAttribute("data-filter");
        buttons.forEach(function (other) {
          other.setAttribute(
            "aria-pressed",
            other === button ? "true" : "false"
          );
        });
        var shown = 0;
        items.forEach(function (item) {
          var match =
            value === "all" ||
            (item.getAttribute("data-category") || "")
              .split(" ")
              .indexOf(value) !== -1;
          item.hidden = !match;
          if (match) shown += 1;
        });
        if (status) {
          status.textContent =
            shown + (shown === 1 ? " item shown." : " items shown.");
        }
      });
    });
  });

  /* Route search on the not-found page */
  var search = document.querySelector("[data-route-search]");
  var routeList = document.querySelector("[data-route-list]");
  if (search && routeList) {
    var entries = routeList.querySelectorAll("li");
    var empty = document.querySelector("[data-route-empty]");
    search.addEventListener("input", function () {
      var query = search.value.trim().toLowerCase();
      var shown = 0;
      entries.forEach(function (entry) {
        var match =
          !query || entry.textContent.toLowerCase().indexOf(query) !== -1;
        entry.hidden = !match;
        if (match) shown += 1;
      });
      if (empty) empty.hidden = shown !== 0;
    });
  }
})();
