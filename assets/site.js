"use strict";
const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const zh = document.documentElement.lang === "zh-CN";
const film = $("#film"), video = $("video"), cite = $("#citation");
const projectNames = all("[data-project]").map(button => button.dataset.project);

function showProject(id) {
  if (!projectNames.includes(id)) id = projectNames[0];
  for (const item of all(".project")) item.hidden = item.id !== id;
  for (const b of all("[data-project]")) b.setAttribute("aria-pressed", b.dataset.project === id);
}
function filterPapers(mode) {
  for (const item of all("[data-status]")) item.hidden = mode !== "all" && item.dataset.status !== mode;
  for (const b of all("[data-filter]")) b.setAttribute("aria-pressed", b.dataset.filter === mode);
}
function readHash() {
  const target = location.hash.slice(1);
  if (projectNames.includes(target)) {
    showProject(target);
    $("#research").scrollIntoView({behavior:"instant"});
  }
  if (target === "sqrcf-paper") filterPapers("submitted");
  else if (target.startsWith("paper-")) filterPapers("all");
}
document.documentElement.classList.add("enhanced");
showProject(location.hash.slice(1));
readHash();
window.addEventListener("hashchange", readHash);
for (const b of all("[data-project]")) b.onclick = () => {
  showProject(b.dataset.project);
  history.replaceState(null, "", "#" + b.dataset.project);
};
for (const b of all("[data-filter]")) b.onclick = () => filterPapers(b.dataset.filter);
$('a[href="#sqrcf-paper"]').onclick = () => filterPapers("submitted");
$("#language").addEventListener("click", event => {
  const active = $("nav [aria-current]");
  const anchor = scrollY < 100 ? "" : active?.hash || location.hash;
  event.currentTarget.hash = anchor === "#research" ? $("[data-project][aria-pressed=true]").dataset.project : anchor;
});
for (const a of all(".play")) a.onclick = event => {
  if (!film.showModal || event.ctrlKey || event.metaKey) return;
  event.preventDefault();
  film.showModal();
  video.play().catch(() => {});
};
film.addEventListener("close", () => video.pause());
for (const b of all("[data-close]")) b.onclick = () => b.closest("dialog").close();
for (const d of all("dialog")) d.onclick = e => {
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
