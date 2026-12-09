"use strict";
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const menu = document.querySelector(".menu"),
  nav = document.querySelector("#links");
const servicesNav = nav.querySelector(".services-nav");
const serviceLinks = document.createElement("ul");
serviceLinks.className = "service-dropdown";
// "" or "../" locally; "/" on the release build, which uses clean URLs without .html.
const siteBase = (
  document.querySelector('script[src$="app.js"]')?.getAttribute("src") ||
  "app.js"
).replace("app.js", "");
const ext = siteBase.startsWith("/") ? "" : ".html";
document
  .querySelectorAll(
    ".service-list li, .property, .steps article, .principles > div, .hub-card a",
  )
  .forEach((el) => el.setAttribute("data-tilt", ""));
[
  ["ndis-accommodation-tenancy-assistance", "Accommodation & Tenancy"],
  ["ndis-employment-education-support", "Employment & Education"],
  ["ndis-life-stage-transition-support", "Life Stage & Transition"],
  ["ndis-daily-personal-activities", "Daily Personal Activities"],
  ["ndis-travel-transport-assistance", "Travel & Transport"],
  ["ndis-home-modifications", "Home Modifications"],
  ["ndis-shared-living-daily-support", "Shared Living Daily Support"],
  [
    "ndis-innovative-community-participation",
    "Innovative Community Participation",
  ],
  ["ndis-life-skills-development", "Life Skills Development"],
  ["ndis-household-tasks", "Household Tasks"],
  ["ndis-social-community-participation", "Social & Community Participation"],
  ["ndis-therapeutic-supports", "Therapeutic Supports"],
  ["ndis-group-centre-activities", "Group & Centre Activities"],
].forEach(([slug, name]) => {
  const item = document.createElement("li");
  const link = document.createElement("a");
  link.href = siteBase + "services/" + slug + ext;
  link.textContent = name;
  if (location.pathname.replace(/\.html$/, "").endsWith("/services/" + slug))
    link.setAttribute("aria-current", "page");
  item.append(link);
  serviceLinks.append(item);
});
const progress = document.querySelector(".progress");
if (progress) {
  const setProgress = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    progress.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  };
  addEventListener("scroll", setProgress, { passive: true });
  setProgress();
}
const tocLinks = document.querySelectorAll(".toc a");
if (tocLinks.length && "IntersectionObserver" in window) {
  const tocObserver = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (e.isIntersecting)
          tocLinks.forEach((a) =>
            a.classList.toggle("active", a.hash === "#" + e.target.id),
          );
      }),
    { rootMargin: "-40% 0px -55% 0px" },
  );
  tocLinks.forEach((a) => {
    const target = document.querySelector(a.hash);
    if (target) tocObserver.observe(target);
  });
}
servicesNav.append(serviceLinks);
servicesNav.addEventListener("pointerenter", () =>
  servicesNav.classList.remove("dismissed"),
);
servicesNav.addEventListener("focusin", () =>
  servicesNav.classList.remove("dismissed"),
);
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
  if (e.key === "Escape" && serviceLinks.getClientRects().length) {
    if (servicesNav.contains(document.activeElement))
      servicesNav.querySelector("a").focus();
    servicesNav.classList.add("dismissed");
    return;
  }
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
document.querySelector("#enquiry")?.addEventListener("submit", (e) => {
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
const askedInterest = new URLSearchParams(location.search).get("interest");
const interestField = document.querySelector("#interest");
if (askedInterest && interestField) interestField.value = askedInterest;
const year = document.querySelector("#year");
if (year) year.textContent = new Date().getFullYear();
const submit = document.querySelector('#enquiry button[type="submit"]');
if (submit) submit.disabled = false;
// funding scale: tilts while in view, eases back when out
if ("IntersectionObserver" in window && !reduced.matches) {
  const scaleObs = new IntersectionObserver(
    (entries) => entries.forEach((e) => e.target.classList.toggle("on", e.isIntersecting)),
    { threshold: 0.55 },
  );
  document.querySelectorAll(".balance:not(.split)").forEach((b) => scaleObs.observe(b));
}
