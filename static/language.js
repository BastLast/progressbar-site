// A language chosen by hand is remembered, and the root of the site opens in it. Otherwise, offer that of the visitor.
(() => {
  const links = [...document.querySelectorAll(".languages li a")]
  const short = tag => tag.toLowerCase().split("-")[0]
  const here = short(document.documentElement.lang)
  const mine = document.querySelector(".mine")
  let chosen = null
  try { chosen = localStorage.getItem("language") } catch {}
  const wanted = chosen || navigator.languages.map(short).find(tag => links.some(link => short(link.hreflang) === tag))
  const link = wanted !== here && links.find(link => short(link.hreflang) === wanted)
  if (link) {
    mine.href = link.href
    mine.textContent = link.textContent
    mine.lang = mine.hreflang = link.hreflang
    mine.hidden = false
  }
  for (const link of [mine, ...links]) link.addEventListener("click", () => {
    try { localStorage.setItem("language", short(link.hreflang)) } catch { if (short(link.hreflang) === "en") link.hash = "en" }
  })
  const menu = document.querySelector(".languages")
  addEventListener("keydown", event => { if (event.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus() } })
  addEventListener("click", event => { if (!menu.contains(event.target)) menu.open = false })
})()
