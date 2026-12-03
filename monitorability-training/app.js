"use strict";

const toast = document.querySelector(".toast");
const postCount = document.querySelectorAll(".post").length;
let toastTimer;

function notify(message) {
  toast.textContent = message;
  toast.classList.add("visible");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("visible"), 2600);
}

function postText(post) {
  // Keep copied text in sync with the visible post.
  const parts = [...post.querySelectorAll(".post-title, .post-copy, .model-quote")].map(el =>
    el.matches(".model-quote")
      ? `${el.querySelector("h3").textContent.trim()}: ${el.querySelector("blockquote").textContent.trim()}`
      : el.innerText.trim()
  );
  return `${Number(post.dataset.number)}/${postCount}\n\n${parts.join("\n\n")}`;
}

function threadText() {
  return [...document.querySelectorAll(".post")].map(postText).join("\n\n———\n\n");
}

async function copyText(text, message) {
  try {
    await navigator.clipboard.writeText(text);
    notify(message);
  } catch {
    notify("Clipboard unavailable here. Select the text to copy it.");
  }
}

document.querySelectorAll(".copy-post").forEach(button => {
  button.addEventListener("click", () => copyText(postText(button.closest(".post")), "Post copied."));
});
document.querySelectorAll(".copy-thread").forEach(button => {
  button.addEventListener("click", () => copyText(threadText(), `All ${postCount} posts copied. Graphics are available separately.`));
});
document.querySelectorAll(".download-thread").forEach(button => {
  button.addEventListener("click", () => {
    const url = URL.createObjectURL(new Blob([threadText()], { type: "text/plain;charset=utf-8" }));
    const link = document.createElement("a");
    link.href = url;
    link.download = "monitorability-is-trainable-thread.txt";
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });
});

const dialog = document.querySelector(".lightbox");
const lightboxImage = document.querySelector(".lightbox-image");
const lightboxDownload = document.querySelector(".lightbox-download");

document.querySelectorAll(".figure-open").forEach(button => {
  button.addEventListener("click", () => {
    lightboxImage.src = button.dataset.figure;
    lightboxImage.alt = button.querySelector("img").alt;
    lightboxDownload.href = button.dataset.figure;
    dialog.showModal();
    document.body.classList.add("modal-open");
    document.querySelector(".lightbox-body").scrollTo(0, 0);
  });
});
document.querySelector(".lightbox-close").addEventListener("click", () => dialog.close());
dialog.addEventListener("close", () => document.body.classList.remove("modal-open"));
dialog.addEventListener("click", event => {
  if (event.target === dialog) {
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
  }
});

const navLinks = [...document.querySelectorAll(".sidebar nav a")];
const navTargets = navLinks.map(link => document.querySelector(link.getAttribute("href")));
const progress = document.querySelector(".reading-progress span");
let updatePending = false;

function updateReadingPosition() {
  const maximum = document.documentElement.scrollHeight - window.innerHeight;
  progress.style.width = `${maximum > 0 ? Math.min(100, window.scrollY / maximum * 100) : 0}%`;
  let current = 0;
  navTargets.forEach((section, index) => {
    if (section.getBoundingClientRect().top <= window.innerHeight * 0.38) current = index;
  });
  navLinks.forEach((link, index) => {
    link.classList.toggle("active", index === current);
    if (index === current) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
  updatePending = false;
}
function scheduleReadingUpdate() {
  if (!updatePending) {
    updatePending = true;
    requestAnimationFrame(updateReadingPosition);
  }
}
window.addEventListener("scroll", scheduleReadingUpdate, { passive: true });
window.addEventListener("resize", scheduleReadingUpdate);
window.addEventListener("load", scheduleReadingUpdate);
updateReadingPosition();

