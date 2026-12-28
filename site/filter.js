(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var search = document.getElementById("search");
  var count = document.getElementById("count");
  var empty = document.getElementById("empty");
  var chips = Array.prototype.slice.call(document.querySelectorAll("button[data-filter]"));
  var articles = Array.prototype.slice.call(document.querySelectorAll("article.term"));
  var groups = Array.prototype.slice.call(document.querySelectorAll("section.group"));

  function activeFamilies() {
    var active = {};
    chips.forEach(function (chip) {
      if (chip.getAttribute("aria-pressed") === "true") {
        active[chip.getAttribute("data-filter")] = true;
      }
    });
    return active;
  }

  function matches(article, words, families) {
    if (!families[article.getAttribute("data-family")]) {
      return false;
    }
    var text = article.getAttribute("data-search");
    return words.every(function (word) {
      return text.indexOf(word) !== -1;
    });
  }

  function apply() {
    var words = search.value.toLowerCase().split(/\s+/).filter(Boolean);
    var families = activeFamilies();
    var shown = 0;
    articles.forEach(function (article) {
      var visible = matches(article, words, families);
      article.hidden = !visible;
      if (visible) {
        shown += 1;
      }
    });
    groups.forEach(function (group) {
      group.hidden = group.querySelectorAll("article.term:not([hidden])").length === 0;
    });
    count.textContent = shown + " of " + articles.length + " terms";
    empty.hidden = shown !== 0;
  }

  function resetFilters() {
    search.value = "";
    chips.forEach(function (chip) {
      chip.setAttribute("aria-pressed", "true");
    });
    apply();
  }

  // Turns "#gate" into "gate"; malformed escapes are not targets.
  function fragmentId(hash) {
    try {
      return decodeURIComponent(hash.slice(1));
    } catch (error) {
      return "";
    }
  }

  // Reveals a filtered-out term or group, then scrolls to it. Called for in-page
  // links, including links whose hash is already current, and for hash changes.
  function showTarget(id) {
    var target = id ? document.getElementById(id) : null;
    if (!target || !(target.classList.contains("term") || target.classList.contains("group"))) {
      return;
    }
    if (target.hidden) {
      resetFilters();
    }
    target.scrollIntoView();
  }

  // The sticky header covers the top of the viewport; scroll targets clear it.
  function measureHeader() {
    if (header) {
      var offset = Math.ceil(header.getBoundingClientRect().height + 16);
      document.documentElement.style.setProperty("--header-offset", offset + "px");
    }
  }

  search.addEventListener("input", apply);
  search.form.addEventListener("submit", function (event) {
    event.preventDefault();
  });
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var pressed = chip.getAttribute("aria-pressed") === "true";
      chip.setAttribute("aria-pressed", pressed ? "false" : "true");
      apply();
    });
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey) {
      return;
    }
    var target = event.target;
    var tag = target && target.tagName ? target.tagName : "";
    var editable = target && target.isContentEditable;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || editable) {
      return;
    }
    event.preventDefault();
    search.focus();
  });
  document.addEventListener("click", function (event) {
    var target = event.target;
    var link = target && target.closest ? target.closest('a[href^="#"]') : null;
    if (link) {
      showTarget(fragmentId(link.getAttribute("href")));
    }
  });
  window.addEventListener("hashchange", function () {
    showTarget(fragmentId(window.location.hash));
  });
  window.addEventListener("resize", measureHeader);

  measureHeader();
  apply();
  showTarget(fragmentId(window.location.hash));
})();
