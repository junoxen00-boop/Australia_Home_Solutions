"use strict";
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const menu = document.querySelector(".menu"),
  nav = document.querySelector("#links");
function closeMenu() {
  menu.setAttribute("aria-expanded", "false");
  nav.classList.remove("open");
}
menu.addEventListener("click", () => {
  const open = menu.getAttribute("aria-expanded") !== "true";
  menu.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
});
nav
  .querySelectorAll("a")
  .forEach((a) => a.addEventListener("click", closeMenu));
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && nav.classList.contains("open")) {
    closeMenu();
    menu.focus();
  }
});
if ("IntersectionObserver" in window && !reduced.matches) {
  const observer = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add("visible");
          observer.unobserve(e.target);
        }
      }),
    { threshold: 0.08 },
  );
  document.documentElement.classList.add("js");
  document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));
}
if (
  matchMedia("(hover:hover) and (pointer:fine)").matches &&
  !reduced.matches
) {
  document.querySelectorAll("[data-tilt]").forEach((el) => {
    let frame = 0;
    el.addEventListener("pointermove", (e) => {
      const r = el.getBoundingClientRect(),
        x = (e.clientX - r.left) / r.width - 0.5,
        y = (e.clientY - r.top) / r.height - 0.5;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        el.style.transform = `perspective(1100px) rotateX(${-y * 7}deg) rotateY(${x * 9}deg)`;
      });
    });
    el.addEventListener("pointerleave", () => {
      cancelAnimationFrame(frame);
      el.style.transform = "";
    });
  });
}
const filters = document.querySelectorAll("[data-filter]");
filters.forEach((btn) =>
  btn.addEventListener("click", () => {
    filters.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
    document.querySelectorAll("[data-category]").forEach((card) => {
      card.hidden =
        btn.dataset.filter !== "all" &&
        card.dataset.category !== btn.dataset.filter;
      if (!card.hidden) card.classList.add("visible");
    });
  }),
);
const rooms = {
  entry:
    "Consider step-free access and adequate space to enter and move through the home.",
  living:
    "Consider circulation space, furniture placement and accessible everyday activities.",
  bedroom:
    "Consider clear movement space, accessible storage and individual equipment requirements.",
};
const roomButtons = document.querySelectorAll("[data-room]");
roomButtons.forEach((btn) =>
  btn.addEventListener("click", () => {
    roomButtons.forEach((b) =>
      b.setAttribute("aria-pressed", String(b === btn)),
    );
    document
      .querySelectorAll("[data-zone]")
      .forEach((z) =>
        z.classList.toggle("active", z.dataset.zone === btn.dataset.room),
      );
    document.querySelector("#room-text").textContent = rooms[btn.dataset.room];
    if (!reduced.matches)
      document.querySelector("#model").style.transform =
        `rotateX(54deg) rotateZ(${{ entry: -35, living: -15, bedroom: -55 }[btn.dataset.room]}deg)`;
  }),
);
document.querySelectorAll("[data-interest]").forEach((a) =>
  a.addEventListener("click", () => {
    document.querySelector("#interest").value = a.dataset.interest;
  }),
);
document.querySelector("#enquiry").addEventListener("submit", (e) => {
  e.preventDefault();
  const data = new FormData(e.currentTarget);
  const content = [
    "Australia Home Solution — enquiry draft",
    ...Array.from(data, ([k, v]) => `${k}: ${v}`),
  ].join("\n");
  const url = URL.createObjectURL(
    new Blob([content], { type: "text/plain;charset=utf-8" }),
  );
  const a = document.createElement("a");
  a.href = url;
  a.download = "australia-home-solution-enquiry.txt";
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  document.querySelector("#form-status").textContent =
    "Your enquiry draft has been prepared. It has not been sent.";
});
document.querySelector("#year").textContent = new Date().getFullYear();
document.querySelector('#enquiry button[type="submit"]').disabled = false;
