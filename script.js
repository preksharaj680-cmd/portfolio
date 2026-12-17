// Smooth-scroll is handled by CSS scroll-behavior.
// Add subtle fade-in on scroll for sections.
const sections = document.querySelectorAll(".section, .hero__inner");

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = "1";
        entry.target.style.transform = "translateY(0)";
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1 }
);

sections.forEach((el) => {
  el.style.opacity = "0";
  el.style.transform = "translateY(16px)";
  el.style.transition = "opacity 0.5s ease, transform 0.5s ease";
  observer.observe(el);
});

// Scroll progress bar + section themes + orb parallax
const progressBar = document.getElementById("progressBar");
const orb1 = document.querySelector(".bg-orb--1");
const orb2 = document.querySelector(".bg-orb--2");

const THEMES = {
  hero: "#0f172a",
  about: "#101a30",
  projects: "#1d1045",
  experience: "#0a2129",
  skills: "#141a3a",
  education: "#0e1830",
  contact: "#0d1e33",
};
const themeSections = document.querySelectorAll(".hero, section[id]");

window.addEventListener("scroll", () => {
  const scrolled = window.scrollY;
  const total = document.documentElement.scrollHeight - window.innerHeight;
  const progress = total > 0 ? scrolled / total : 0;
  progressBar.style.width = progress * 100 + "%";

  // Section-wise background theme
  const marker = scrolled + window.innerHeight * 0.35;
  let active = "hero";
  themeSections.forEach((el) => {
    if (el.offsetTop <= marker) {
      active = el.id || "hero";
    }
  });
  document.body.style.backgroundColor = THEMES[active] || THEMES.hero;

  // Parallax on floating orbs
  if (orb1) orb1.style.translate = `0 ${scrolled * 0.12}px`;
  if (orb2) orb2.style.translate = `0 ${-scrolled * 0.08}px`;
});
