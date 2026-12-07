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
  // Derive the draft from visible text, including the heading and figure context.
  const parts = [...post.querySelectorAll(".post-title, .post-copy")].map(el => el.innerText.trim());
  const caption = post.querySelector(".figure-caption");
  if (caption) parts.push(`Figure note: ${caption.innerText.trim()}`);
  const links = [...new Set([...post.querySelectorAll(".post-copy a")].map(a => a.href))];
  if (links.length) parts.push(links.join("\n"));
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
    link.download = "time-to-train-for-monitorability-thread.txt";
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });
});

const dialog = document.querySelector(".lightbox");
const lightboxImage = document.querySelector(".lightbox-image");
const lightboxDownload = document.querySelector(".lightbox-download");
const lightboxCopy = document.querySelector(".lightbox-copy");

async function copyImage(button) {
  if (!navigator.clipboard?.write || !window.ClipboardItem) {
    notify("Image copying is unavailable in this browser. Use PNG ↓ to save the figure.");
    return;
  }
  button.disabled = true;
  try {
    // Start the clipboard operation during the click gesture (also works in Safari).
    const png = fetch(button.dataset.image).then(response => {
      if (!response.ok) throw new Error("Could not load the figure");
      return response.blob();
    });
    await navigator.clipboard.write([new ClipboardItem({ "image/png": png })]);
    notify("Figure copied as PNG.");
  } catch {
    notify("Could not copy the image. Use PNG ↓, or open the figure and copy it there.");
  } finally {
    button.disabled = false;
  }
}

document.querySelectorAll(".copy-image").forEach(button => {
  button.addEventListener("click", () => copyImage(button));
});

document.querySelectorAll(".figure-open").forEach(button => {
  button.addEventListener("click", () => {
    lightboxImage.src = button.dataset.figure;
    lightboxImage.alt = button.querySelector("img").alt;
    lightboxDownload.href = button.dataset.figure;
    lightboxCopy.dataset.image = button.dataset.figure;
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
