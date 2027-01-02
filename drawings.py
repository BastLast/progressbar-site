"""The screens of the game shown on the home page. The cat is drawn here, to breathe and to wake up; the others are
pictures taken in the game."""


def scene(name, number, x, bar, drawing):
    return f"""<svg class="{name}" viewBox="0 0 840 378" aria-hidden="true">
<text x="{x}" y="132">{number}</text>
<rect class="track" x="59" y="{bar}" width="722" height="15" rx="7.5"/><rect class="fill" x="59" y="{bar}" width="722" height="15" rx="7.5"/>
{drawing}
</svg>"""


def cat():
    return scene("cat", 75, 420, 312, """<g transform="translate(414 315) scale(1.75)"><g class="purr">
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


def picture(name, over=""):
    """A level as the game draws it (static/<name>.webp, see the README), with what moves here drawn over it."""
    return f"""<svg class="{name}" viewBox="0 0 840 378" aria-hidden="true">
<image href="/{name}.webp" width="840" height="378"/>
{over}
</svg>"""


def shake():
    """What is in the bottle, all around its label."""
    return picture("level-12", """<path class="fill" fill-rule="evenodd" d="M75 132H624C655 132 655 149 692 149H743V172H692C655 172 655 190 624 190H75Q59 190 59 174V148Q59 132 75 132ZM140 136V187H233V136Z"/>""")


def turn():
    """The bar goes behind the fox."""
    return picture("level-37", '<path class="fill" d="M66.5 153H328V168H66.5A7.5 7.5 0 0 1 66.5 153ZM512 153H773.5A7.5 7.5 0 0 1 773.5 168H512Z"/>')


def basket():
    return picture("level-80", """<path class="fill" d="M66.5 153H773.5A7.5 7.5 0 0 1 773.5 168H66.5A7.5 7.5 0 0 1 66.5 153Z"/>
<g class="ball"><circle r="26"/><path d="M-26 0H26M0-26V26M-18-19Q-4 0-18 19M18-19Q4 0 18 19"/></g>""")


def hardcore():
    """A bar breaks over it, as at each fall in the game."""
    return picture("hardcore", """<g class="broken"><path d="M-3-12L5-3L-4 4L2 12H-330A12 12 0 0 1-330-12Z"/><path d="M-3-12L5-3L-4 4L2 12H330A12 12 0 0 0 330-12Z"/></g>""")


def workshop(code):
    return picture(f"workshop-{code}")
