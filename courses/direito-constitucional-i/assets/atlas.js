(() => {
  "use strict";

  const chapters = [...document.querySelectorAll(".atlas-chapter")].map((section) => {
    const records = [...section.querySelectorAll("[data-record]")];
    return {
      records,
      choices: [...section.querySelectorAll("[data-choice]")],
      markers: [...section.querySelectorAll("[data-points]")],
      status: section.querySelector(".atlas-status"),
      current: records[0].id,
    };
  });

  function select(chapter, id, announce = false) {
    chapter.current = id;
    let shown;
    for (const record of chapter.records) {
      record.hidden = record.id !== id;
      if (!record.hidden) shown = record;
    }
    for (const choice of chapter.choices) {
      choice.setAttribute("aria-current", String(choice.dataset.choice === id));
    }
    for (const marker of chapter.markers) {
      if (marker.dataset.points.split(" ").includes(id)) {
        marker.setAttribute("aria-current", "location");
      } else {
        marker.removeAttribute("aria-current");
      }
    }
    if (announce) {
      const place = shown.querySelector(".atlas-record-place").textContent.trim();
      const title = shown.querySelector("h3").textContent;
      chapter.status.textContent = place + " · " + title;
    }
  }

  function visit(event, chapter, id) {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (location.hash !== "#" + id) history.pushState(null, "", "#" + id);
    select(chapter, id, true);
  }

  function selectFromLocation() {
    const id = location.hash.slice(1);
    for (const chapter of chapters) {
      const target = chapter.records.find((record) => record.id === id);
      select(chapter, target ? target.id : chapter.records[0].id);
    }
  }

  for (const chapter of chapters) {
    select(chapter, chapter.current);
    for (const choice of chapter.choices) {
      choice.addEventListener("click", (event) => visit(event, chapter, choice.dataset.choice));
    }
    for (const marker of chapter.markers) {
      marker.addEventListener("click", (event) => {
        const ids = marker.dataset.points.split(" ");
        const next = (ids.indexOf(chapter.current) + 1) % ids.length;
        visit(event, chapter, ids[next]);
        if (event.defaultPrevented && matchMedia("(max-width: 730px)").matches) {
          const heading = chapter.records.find((record) => record.id === ids[next]).querySelector("h3");
          heading.focus();
        }
      });
    }
  }

  selectFromLocation();
  addEventListener("popstate", selectFromLocation);
  addEventListener("hashchange", selectFromLocation);

  // Keep the shared site utilities reachable without placing them over the map
  // or the study text. The atlas already has a section index in its own flow.
  const tools = document.querySelector(".atlas-tools");
  const utilitySelectors = [".of-dock", ".cu-plane", ".cu-hl-open"];
  const mountUtilities = () => {
    const controls = utilitySelectors.map((selector) => document.querySelector(selector));
    for (const control of controls) {
      if (control && control.parentElement !== tools) tools.append(control);
    }
    return controls.every(Boolean);
  };
  if (!mountUtilities()) {
    const observer = new MutationObserver(() => {
      if (mountUtilities()) observer.disconnect();
    });
    observer.observe(document.body, {childList: true});
  }

  const themeControl = document.querySelector(".theme-toggle");
  themeControl.setAttribute("aria-pressed", String(document.documentElement.dataset.theme === "dark"));
  themeControl.addEventListener("click", () => {
    const night = document.documentElement.dataset.theme !== "dark";
    document.documentElement.dataset.theme = night ? "dark" : "light";
    themeControl.setAttribute("aria-pressed", String(night));
    try {
      localStorage.setItem("ordenacoes-theme", night ? "dark" : "light");
    } catch {
      // Theme still applies when storage is unavailable.
    }
  });
})();
