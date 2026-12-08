(() => {
  "use strict";

  for (const form of document.querySelectorAll(".mj-exams-question")) {
    const answer = form.querySelector("details");
    const verdict = form.querySelector(".mj-exams-verdict");

    function clearVerdict() {
      verdict.textContent = "";
    }

    answer.addEventListener("toggle", () => {
      if (!answer.open) return;
      const guess = form.querySelector("input:checked");
      verdict.textContent = guess
        ? guess.value === form.dataset.answer ? "Você acertou." : "Revise o critério abaixo."
        : "";
    });
    form.addEventListener("change", () => {
      answer.open = false;
      clearVerdict();
    });
    form.addEventListener("submit", (event) => event.preventDefault());
  }

  const theme = document.querySelector(".theme-toggle");
  const root = document.documentElement;
  theme.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
  theme.addEventListener("click", () => {
    const night = root.dataset.theme !== "dark";
    root.dataset.theme = night ? "dark" : "light";
    theme.setAttribute("aria-pressed", String(night));
    try {
      localStorage.setItem("ordenacoes-theme", night ? "dark" : "light");
    } catch {
      // The theme applies for the current page even when storage is unavailable.
    }
  });

  const tools = document.querySelector(".mj-exams-tools");
  const selectors = [".of-dock", ".cu-plane", ".cu-hl-open"];

  function mountUtilities() {
    const controls = selectors.map((selector) => document.querySelector(selector));
    for (const control of controls) {
      if (control && control.parentElement !== tools) tools.append(control);
    }
    return controls.every(Boolean);
  }

  if (!mountUtilities()) {
    const observer = new MutationObserver(() => {
      if (mountUtilities()) observer.disconnect();
    });
    observer.observe(document.body, { childList: true });
  }
})();
