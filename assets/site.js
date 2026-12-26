"use strict";
const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const zh = document.documentElement.lang === "zh-CN";
const film = $("#film"), video = $("video"), cite = $("#citation");

function filterPapers(mode) {
  for (const item of all("[data-status]")) item.hidden = mode !== "all" && item.dataset.status !== mode;
  for (const b of all("[data-filter]")) b.setAttribute("aria-pressed", b.dataset.filter === mode);
}
function readHash() {
  const target = location.hash.slice(1);
  if (target === "sqrcf-paper") filterPapers("submitted");
  else if (target.startsWith("paper-")) filterPapers("all");
}
readHash();
window.addEventListener("hashchange", readHash);
for (const b of all("[data-filter]")) b.onclick = () => filterPapers(b.dataset.filter);
$('a[href="#sqrcf-paper"]').onclick = () => filterPapers("submitted");
$("#language").addEventListener("click", event => {
  // Preserve the visible project, including links to the second row and mobile cards.
  const anchor = scrollY < 100 ? "" : $("nav [aria-current]")?.hash || location.hash;
  const researchTop = $("#research").getBoundingClientRect().top;
  if (anchor !== "#research" && researchTop > 160) {
    event.currentTarget.hash = anchor;
    return;
  }
  const visible = all(".project").filter(el => {
    const rect = el.getBoundingClientRect();
    return rect.bottom > 124 && rect.top < innerHeight;
  });
  const target = visible.find(el => "#" + el.id === location.hash) ||
                 visible.find(el => el.getBoundingClientRect().top < 160 && el.getBoundingClientRect().bottom > 220);
  event.currentTarget.hash = target ? "#" + target.id : "#research";
});
const figureView = $("#figure-view");
const figureScroll = figureView.querySelector(".figure-scroll");
const figureZoom = $("#figure-zoom");
function setFigureZoom(zoomed) {
  figureScroll.classList.toggle("zoomed", zoomed);
  figureZoom.textContent = zoomed ? (zh ? "适应屏幕" : "Fit to screen") : (zh ? "放大 2×" : "Zoom 2×");
  figureScroll.scrollTo(0, 0);
}
figureZoom.onclick = figureScroll.querySelector("img").onclick = () => {
  setFigureZoom(!figureScroll.classList.contains("zoomed"));
};
for (const link of all(".paper-figure")) link.onclick = event => {
  if (!figureView.showModal || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  const title = link.querySelector(".figure-caption span").textContent;
  const description = link.querySelector("img").alt;
  $("#figure-title").textContent = title;
  figureView.querySelector("p").textContent = description;
  figureView.querySelector("a").href = link.href;
  const image = figureView.querySelector("img");
  image.alt = description;
  image.src = link.href;
  figureView.showModal();
  setFigureZoom(window.matchMedia("(max-width: 600px)").matches);
};
for (const a of all(".play")) a.onclick = event => {
  if (!film.showModal || event.ctrlKey || event.metaKey) return;
  event.preventDefault();
  film.showModal();
  video.play().catch(() => {});
};
film.addEventListener("close", () => video.pause());
for (const b of all("[data-close]")) b.onclick = () => b.closest("dialog").close();
for (const d of all("dialog")) d.onclick = e => {
  if (e.target !== d) return;
  const r = d.getBoundingClientRect();
  if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close();
};
for (const b of all("[data-cite]")) b.onclick = () => {
  $("#citation p").textContent = b.dataset.cite;
  $("#copy").textContent = zh ? "复制引用" : "Copy citation";
  cite.showModal();
};
$("#copy").onclick = async () => {
  const p = $("#citation p");
  try {
    await navigator.clipboard.writeText(p.textContent);
    $("#copy").textContent = zh ? "已复制" : "Copied";
  } catch {
    window.getSelection().selectAllChildren(p);
    $("#copy").textContent = zh ? "请复制选中的文字" : "Copy the selected text";
  }
};
const sections = all("main section"), menu = all("nav a");
function highlight() {
  let current = sections.filter(s => s.getBoundingClientRect().top < 142).pop();
  if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) current = sections.at(-1);
  menu.forEach(a => {
    if (a.hash.slice(1) === current?.id) a.setAttribute("aria-current","location");
    else a.removeAttribute("aria-current");
  });
}
window.addEventListener("scroll",highlight,{passive:true});
highlight();
