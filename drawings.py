"""The levels of the game that no button can tell, drawn after those of the game (Level53, Level97 and Level60),
a little larger: a page is often read on a narrow phone."""
import random


def scene(name, number, x, bar, drawing):
    return f"""<svg class="{name}" viewBox="0 0 840 378" aria-hidden="true">
<text x="{x}" y="132">{number}</text>
<rect class="track" x="59" y="{bar}" width="722" height="15" rx="7.5"/><rect class="fill" x="59" y="{bar}" width="722" height="15" rx="7.5"/>
{drawing}
</svg>"""


def rain():
    """What falls on the umbrella stops there, until it is folded."""
    drops = ""
    chance = random.Random(30)
    for i in range(44):
        x = 20 + 800 * (i + chance.random()) / 44
        away = (x - 420) / 170
        end = 209 - (1 - away * away) * 75 if abs(away) < 1 else 312 if 59 < x < 781 else 400
        still = end * chance.random()
        drops += (f'<path d="M{x:.0f} 0v-13" style="--end:{end:.0f}px;--still:{still:.0f}px;'
                  f'animation-delay:-{chance.random():.2f}s"{" class=\'dry\'" if abs(away) < 1 else ""}/>')
    return scene("rain", 30, 135, 315, f"""<g class="drops">{drops}</g>
<g transform="translate(420 312) scale(1.3) translate(-420 -302)"><g class="umbrella"><path d="M420 127V286q0 12 10 12t10-12"/>
<g class="cloth"><path fill="#000" d="M291 195Q420 79 549 195Q506 166 463 195Q420 166 377 195Q334 166 291 195Z"/>
<path stroke-width="3" d="M420 137Q384 146 377 195M420 137Q456 146 463 195"/></g></g></g>""")


def cat():
    return scene("cat", 55, 420, 312, """<g transform="translate(414 315) scale(1.75)"><g class="purr">
<g class="body"><path class="part" d="M-70 0C-102-8-92-52-54-66C-20-78 34-74 62-46C84-24 84 0 62 0Z"/>
<path class="line" stroke-width="4.5" d="M-28-71Q-29-62-20-54M-10-73Q-11-63-3-53M8-72Q6-63 13-55M-20-8C-10-34-40-50-62-36"/></g>
<path class="line" stroke-width="20" d="M-74-12C-66 4-34-4-10-7Q4-9 14-8M40-6H82"/>
<path class="limb" stroke-width="13" d="M-74-12C-66 4-34-4-10-7Q4-9 14-8"/><path class="limb" stroke-width="11" d="M40-6H82"/>
<g transform="translate(54 -30)"><path class="part" d="M-29 2C-31-8-31-30-27-42Q-25-46-21-42L-9-26Q0-28 9-26L21-42Q25-46 27-42C31-30 31-8 29 2C28 18 13 23 0 23C-13 23-28 18-29 2Z"/>
<path class="line" stroke-width="4" d="M-21-33L-18-26M21-33L18-26M-7-22L-6-15M0-22V-12M7-22L6-15"/>
<path class="line asleep" stroke-width="3.5" d="M-20 0Q-13 6-6 0M6 0Q13 6 20 0"/><path class="line pleased" stroke-width="3.5" d="M-20 2Q-13-6-6 2M6 2Q13-6 20 2"/>
<path class="line" stroke-width="2" d="M-18 8L-27 6.500M-18 12L-27 13M18 8L27 6.500M18 12L27 13"/><path class="limb" stroke-width="2" d="M-28 6.400L-41 3M-28 13.200L-41 15M28 6.400L41 3M28 13.200L41 15"/>
<path d="M-4.500 7Q0 5 4.500 7L0 12Z"/><path class="line" stroke-width="2.500" d="M-7 15Q-3 18 0 13Q3 18 7 15"/></g>
<g class="snore"><path d="M96-66h9l-9 11h9"/><path d="M100-86h12l-12 14h12"/></g></g></g>""")


def basket():
    net = "".join(f"M{448 + k * 11} 126L{448 + b * 9.5:.1f} 139L{448 + k * 7.7:.1f} 153"
                  for k in range(-2, 3) for b in (max(-2, k - .5), min(2, k + .5)))
    return scene("basket", 60, 420, 290, f"""<g transform="translate(448 126) scale(1.7) translate(-442 -112)"><path class="net" d="{net}"/><path class="rim" d="M425 126H471"/></g>
<g class="ball"><circle r="32"/><path d="M-32 0H32M0-32V32M-22-23Q-5 0-22 23M22-23Q5 0 22 23"/></g>""")
