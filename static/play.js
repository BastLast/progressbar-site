// The page is a bar: scrolling fills half of it, the levels to play fill the rest.
(() => {
  const root = document.documentElement
  const still = matchMedia("(prefers-reduced-motion: reduce)")
  const sections = [...document.querySelectorAll("main > section")]
  const ways = sections.filter(section => section.dataset.way)
  const total = document.querySelector(".total")
  const page = document.querySelector(".page")
  const percent = document.querySelector(".percent")
  const say = document.querySelector("[role=status]")
  const done = new Map(ways.map(way => [way, 0]))
  const clamp = (value, max = 1) => Math.min(max, Math.max(0, value))

  // What scrolling alone gives to a section that asks for something
  const GIVEN = { press: 38, shake: 22, turn: 22, rain: 22, cat: 22, basket: 22, nothing: 12 }

  function draw() {
    const height = innerHeight
    const end = root.scrollHeight - height
    const read = end > 0 ? clamp(scrollY / end) : 1
    const sum = [...done.values()].reduce((a, b) => a + b, 0) / ways.length
    // The last pixels of a scroll are often missing
    // Once full, it stays full
    const all = total.classList.contains("full") ? 100 : (read > .995 ? 1 : read) * 50 + sum * 50
    for (const section of sections) {
      if (section === total) continue
      const box = section.getBoundingClientRect()
      const way = section.dataset.way
      const seen = way === "press" ? 1 : clamp((height - box.top) / Math.min(box.height, height * .95))
      const given = seen * (way ? GIVEN[way] : 100)
      const full = way ? done.get(section) : 0
      section.style.setProperty("--p", given + (100 - given) * full + "%")
      if (way) section.style.setProperty("--g", full)
    }
    total.style.setProperty("--p", all + "%")
    page.style.setProperty("--t", all / 100)
    page.setAttribute("aria-valuenow", Math.floor(all))
    percent.textContent = Math.floor(all) + " %"
    if (all >= 100 && !total.classList.contains("full")) {
      total.classList.add("full")
      say.textContent = total.querySelector(".done").textContent
    }
  }

  let asked = false
  function ask() {
    if (asked) return
    asked = true
    requestAnimationFrame(() => { asked = false; draw() })
  }
  addEventListener("scroll", ask, { passive: true })
  addEventListener("resize", ask)

  function fill(section, value) {
    const before = done.get(section)
    if (before === 1) return
    // Ten times a tenth is not quite one
    const full = value > .999
    done.set(section, full ? 1 : clamp(value))
    if (full) {
      say.textContent = "100 %"
      navigator.vibrate?.(30)
    }
    ask()
  }
  const add = (section, more) => fill(section, done.get(section) + more)
  const find = name => ways.find(way => way.dataset.way === name)

  // Press
  const press = find("press")
  press.querySelector(".key").addEventListener("click", () => add(press, .1))

  // Shake: with a finger or a mouse, with the arrows, by a click, or for real where the phone lets us know
  const shake = find("shake")
  const held = shake.querySelector(".phone")
  const move = x => {
    if (still.matches) return
    held.style.setProperty("--x", x + "px")
    held.style.setProperty("--r", -3 + x / 14 + "deg")
  }
  let from = null, last = 0, dragged = 0
  held.addEventListener("pointerdown", event => {
    from = last = event.clientX
    dragged = 0
    held.setPointerCapture(event.pointerId)
  })
  held.addEventListener("pointermove", event => {
    if (from === null) return
    const step = Math.abs(event.clientX - last)
    last = event.clientX
    dragged += step
    move(Math.max(-90, Math.min(90, event.clientX - from)))
    add(shake, step / Math.max(1400, innerWidth * 1.6))
  })
  for (const over of ["pointerup", "pointercancel"]) held.addEventListener(over, () => { from = null; move(0) })
  const jolt = side => {
    move(side * 40)
    setTimeout(() => move(0), 90)
    add(shake, .09)
  }
  let side = 1
  held.addEventListener("click", () => { if (dragged < 12) jolt(side = -side); dragged = 0 })
  held.addEventListener("keydown", event => {
    const way = { ArrowLeft: -1, ArrowRight: 1 }[event.key]
    if (way) { event.preventDefault(); jolt(way) }
  })
  if (window.DeviceMotionEvent && !DeviceMotionEvent.requestPermission) {
    addEventListener("devicemotion", ({ acceleration: a }) => {
      if (!a || a.x === null || !inView(shake)) return
      const force = Math.hypot(a.x, a.y, a.z)
      if (force > 12) add(shake, .02)
    })
  }

  function inView(section) {
    const { top, bottom } = section.getBoundingClientRect()
    return top < innerHeight * .45 && bottom > innerHeight * .55
  }

  // A tap, a drag of any length or the keyboard: whatever someone tries works
  function gesture(phone, act) {
    let start = null, moved = false
    phone.addEventListener("pointerdown", event => {
      start = [event.clientX, event.clientY]
      moved = false
      phone.setPointerCapture(event.pointerId)
    })
    phone.addEventListener("pointerup", event => {
      moved = start !== null && Math.hypot(event.clientX - start[0], event.clientY - start[1]) > 12
      start = null
      if (moved) act()
    })
    phone.addEventListener("pointercancel", () => { start = null })
    // A mouse also clicks at the end of a drag; the keyboard clicks without any pointer
    phone.addEventListener("click", event => { if (!moved || event.detail === 0) act() })
  }

  // Turn over: the drawn phone follows the finger, and fills while it lies on its face
  const turn = find("turn")
  const flat = turn.querySelector(".phone")
  let angle = 0, pulled = 0, grip = null
  const lean = degrees => flat.style.setProperty("--y", degrees + "deg")
  const isOver = () => angle / 180 % 2 !== 0
  flat.addEventListener("pointerdown", event => { grip = event.clientX; pulled = 0 })
  flat.addEventListener("pointermove", event => {
    if (grip === null) return
    pulled = event.clientX - grip
    flat.classList.add("held")
    lean(angle + clamp(pulled / flat.offsetWidth * 1.5 + 1, 2) * 180 - 180)
  })
  const release = () => { grip = null; flat.classList.remove("held"); lean(angle) }
  flat.addEventListener("pointerup", release)
  flat.addEventListener("pointercancel", release)
  gesture(flat, () => {
    angle += pulled < 0 ? -180 : 180
    pulled = 0
    lean(angle)
    flat.classList.toggle("over", isOver())
    flat.setAttribute("aria-pressed", isOver())
    run()
  })

  // The umbrella keeps the bar dry: once folded, the rain fills it
  const rain = find("rain")
  const wet = rain.querySelector(".phone")
  gesture(wet, () => { wet.classList.toggle("shut"); run() })

  // The cat says no, until it does not
  const cat = find("cat")
  const asleep = cat.querySelector(".phone")
  const no = cat.querySelector(".no-no").textContent
  let hush = 0
  gesture(asleep, () => {
    if (done.get(cat) === 1) return
    add(cat, .25)
    clearTimeout(hush)
    asleep.classList.remove("said")
    if (done.get(cat) === 1) return asleep.classList.add("yes")
    void asleep.offsetWidth
    asleep.classList.add("said")
    say.textContent = no
    hush = setTimeout(() => asleep.classList.remove("said"), 1100)
  })

  // Every throw goes in
  const basket = find("basket")
  const ball = basket.querySelector(".ball")
  let flying = false
  gesture(basket.querySelector(".phone"), async () => {
    if (flying) return
    flying = true
    if (!still.matches) {
      const at = (x, y, size = 1, offset) => ({ transform: `translate(${x}px, ${y}px) scale(${size})`, offset })
      const arc = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => at(150 + 307 * i / 8, 257 - 167 * i / 8 - 260 * i / 8 * (1 - i / 8), 1 - .55 * i / 8, i / 8 * .7))
      await ball.animate([...arc, at(457, 257, .9, .82), at(150, 257, 1, 1)], 1300).finished
    }
    flying = false
    add(basket, 1 / 3)
  })

  // What moves by itself rests while it is out of sight
  const eyes = new IntersectionObserver(entries => {
    for (const entry of entries) entry.target.classList.toggle("seen", entry.isIntersecting)
  })
  for (const section of sections) eyes.observe(section)

  // Do nothing: fills as long as nobody touches anything
  const nothing = find("nothing")
  const TOUCHES = ["pointermove", "pointerdown", "keydown", "wheel", "scroll", "touchmove"]
  let quiet = performance.now()
  for (const touch of TOUCHES) addEventListener(touch, () => {
    quiet = performance.now()
    const had = done.get(nothing)
    if (had === 0 || had === 1) return
    fill(nothing, 0)
    nothing.classList.remove("no")
    void nothing.offsetWidth
    nothing.classList.add("no")
  }, { passive: true })

  // One clock for those that fill with time; it stops when none needs it
  let clock = 0, before = 0
  function run() { if (!clock) { before = performance.now(); clock = requestAnimationFrame(tick) } }
  function tick(now) {
    const passed = Math.min(100, now - before)
    before = now
    const lying = isOver() && done.get(turn) < 1
    if (lying) add(turn, passed / 2000)
    const waiting = inView(nothing) && done.get(nothing) < 1
    if (waiting && now - quiet > 700) add(nothing, passed / 5000)
    const pouring = wet.classList.contains("shut") && done.get(rain) < 1
    if (pouring) add(rain, passed / 3000)
    clock = waiting || lying || pouring ? requestAnimationFrame(tick) : 0
  }
  new IntersectionObserver(entries => { if (entries.some(entry => entry.isIntersecting)) run() }, { threshold: [.1, .5, .6, .9] }).observe(nothing)
  addEventListener("scroll", () => { if (inView(nothing)) run() }, { passive: true })

  draw()
})()
