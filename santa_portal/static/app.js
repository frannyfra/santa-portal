// The only JavaScript in the portal: icons, the takeoff countdown, and choosing a day
// without reloading the page. Everything else is built by Flask on the server, and the
// page still works without this file (every day card is a plain ?day=3 link).

// Turn every <i data-lucide="..."> into an SVG icon. Icons are decorative,
// so screen readers skip them (the text next to them says what they mean).
lucide.createIcons({ attrs: { "aria-hidden": "true" } });

const pad = (number) => String(number).padStart(2, "0");
const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Count down to takeoff, every few seconds.
function tickCountdown() {
  const box = document.querySelector("[data-takeoff]");
  if (!box) return;
  const left = Math.max(0, Math.floor((new Date(box.dataset.takeoff) - new Date()) / 1000));
  const units = {
    days: Math.floor(left / 86400),
    hours: pad(Math.floor((left % 86400) / 3600)),
    minutes: pad(Math.floor((left % 3600) / 60)),
  };
  for (const [unit, value] of Object.entries(units)) {
    const el = box.querySelector(`[data-unit="${unit}"]`);
    if (el) el.textContent = value;
  }
}
tickCountdown();
setInterval(tickCountdown, 5000);

// Choosing a day. The day cards, the stops on the hero's path, their labels, the dots and
// the detail panels all say which day they belong to (data-day-card="3" and so on).
// Selecting a day marks the matching ones and shows that day's details.
const strip = document.querySelector("[data-day-strip]");

function selectDay(day, { scroll = true } = {}) {
  const wanted = String(day);
  for (const kind of ["card", "marker", "label", "dot"]) {
    document.querySelectorAll(`[data-day-${kind}]`).forEach((el) => {
      el.classList.toggle("is-selected", el.dataset[`day${kind[0].toUpperCase()}${kind.slice(1)}`] === wanted);
    });
  }
  document.querySelectorAll("[data-day-detail]").forEach((el) => {
    el.hidden = el.dataset.dayDetail !== wanted;
  });
  const count = document.querySelector("[data-day-count]");
  const card = document.querySelector(`[data-day-card="${wanted}"]`);
  if (count && card) count.textContent = card.dataset.dayName;

  // Keep the address bar in step, so the page can be shared or refreshed on this day.
  history.replaceState(null, "", `?day=${wanted}#departments`);

  if (card && scroll) card.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "nearest", inline: "center" });
}

function currentDay() {
  const selected = document.querySelector("[data-day-card].is-selected");
  return selected ? Number(selected.dataset.dayCard) : 1;
}

if (strip) {
  document.querySelectorAll("[data-day-pick], [data-day-marker]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      selectDay(link.dataset.dayPick || link.dataset.dayMarker);
    });
  });

  document.querySelectorAll("[data-step]").forEach((button) => {
    button.addEventListener("click", () => {
      const total = document.querySelectorAll("[data-day-card]").length;
      const day = Math.min(total, Math.max(1, currentDay() + Number(button.dataset.step)));
      selectDay(day);
    });
  });

  // Start with the selected card in the middle of the strip, without scrolling the page.
  const selected = document.querySelector("[data-day-card].is-selected");
  if (selected) strip.scrollLeft = selected.offsetLeft - (strip.clientWidth - selected.clientWidth) / 2;
}
