"use strict";
(() => {
  const TARGET = Date.UTC(2027, 4, 4);
  const DAY = 86400000;
  const fixed = ["01-01", "01-06", "05-01", "05-03", "08-15", "11-01", "11-11", "12-24", "12-25", "12-26"];
  const movable = {
    2026: ["04-05", "04-06", "05-24", "06-04"],
    2027: ["03-28", "03-29", "05-16", "05-27"],
  };
  const holidays = new Set(Object.entries(movable).flatMap(([y, dates]) =>
    [...fixed, ...dates].map(d => `${y}-${d}`)));
  function calculate(today = new Date()) {
    // Use the device's current calendar date; UTC arithmetic avoids DST errors.
    const start = Date.UTC(today.getFullYear(), today.getMonth(), today.getDate());
    const days = Math.max(0, Math.round((TARGET - start) / DAY));
    let workingDays = 0;
    for (let time = start; time < TARGET; time += DAY) {
      const current = new Date(time);
      const weekday = current.getUTCDay();
      if (weekday !== 0 && weekday !== 6 &&
          !holidays.has(current.toISOString().slice(0, 10))) workingDays++;
    }
    return {days, weeks: Math.floor(days / 7), extraDays: days % 7, workingDays};
  }
  if (typeof module !== "undefined" && module.exports) module.exports = {calculate};
  if (typeof document === "undefined") return;
  function refresh() {
    const {days, weeks, extraDays, workingDays} = calculate();
    document.getElementById("days").textContent = days;
    document.getElementById("weeks").textContent = weeks;
    document.getElementById("weeks-caption").textContent =
      "Tygodnie" + (extraDays ? ` + ${extraDays} ${extraDays === 1 ? "dzień" : "dni"}` : "");
    document.getElementById("workdays").textContent = workingDays;
  }
  refresh();
  setInterval(refresh, 30000);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); });
  window.addEventListener("pageshow", refresh);
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("./sw.js").catch(error => console.warn("Offline unavailable", error));
  }
})();
