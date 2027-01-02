"""Original SVG components on a 400-unit registration grid."""

import re
import sys
from pathlib import Path
from random import Random

ink = "#152b42"
white = "#fffdf3"
sun = "#ffca38"
red = "#ed503d"
sea = "#38b8c2"


def svg(path, body, box="0 0 400 400"):
    p = Path(path + ".svg")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"><g stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>\n'
    )
    return body


def path(d, fill="none", w=8, line=ink):
    return f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{w}"/>'


def oval(x, y, rx, ry, c, w=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="{ink}" stroke-width="{w}"/>'


def group(body, t):
    return f'<g transform="{t}">{body}</g>'


def pair(body):
    return body + group(body, "translate(400 0) scale(-1 1)")


def art(name, body):
    return svg("illustrations/" + name, body)


legs = svg(
    "characters/legs",
    pair(
        path("M146 274L128 350", w=15)
        + path("M132 335Q157 336 147 370H77Q58 342 132 335Z", ink)
    ),
)
glove = svg(
    "characters/glove",
    path(
        "M59 254C36 268 16 251 17 235Q-1 223 14 207Q12 188 36 193Q54 162 64 197Q81 191 74 216L68 239Z",
        white,
        6,
    )
    + path("M34 194L38 209M14 207L24 217M17 235L26 236", w=4),
)
down = path("M104 192Q60 198 54 233", w=14) + glove
up = group(down, "rotate(40 104 192) translate(-33 -28)") + path(
    "M106 192L95 151", w=14
)
arms = {
    "idle": pair(down),
    "wave": up + group(down, "translate(400 0) scale(-1 1)"),
    "cheer": pair(up),
    "point": down
    + path("M300 201L338 205", w=15)
    + path(
        "M335 183L386 174Q401 179 384 191L373 195Q390 222 357 231L333 224Z", white, 6
    ),
}
for n, body in arms.items():
    svg("characters/arms/" + n, body)
crown = art(
    "crown",
    path("M92 106L70 18L150 58L200 6L250 58L330 18L308 106Z", sun)
    + path("M85 87H315L312 114H88Z", "#f59b30")
    + path("M184 70L200 44L216 70L200 92Z", red, 5),
)
eyes = pair(
    oval(159, 181, 32, 42, white, 7)
    + oval(165, 189, 12, 18, ink)
    + oval(169, 182, 4, 5, white)
)
gaze = pair(oval(159, 181, 32, 42, white, 7)) + "".join(
    oval(x, 183, 12, 18, ink) + oval(x + 4, 176, 4, 5, white) for x in [174, 256]
)
brows = {
    "calm": "M125 125Q150 111 178 125M222 125Q250 111 275 125",
    "angry": "M121 133L184 158M216 158L279 133",
    "confused": "M125 114Q148 91 179 110M222 147L273 130",
    "sad": "M120 142Q166 139 177 117M223 117Q234 139 280 142",
    "surprised": "M124 119Q147 94 178 104M222 104Q250 94 276 119",
    "happy": "M127 128Q151 104 177 125M223 125Q249 104 273 128",
    "blink": "M126 137H177M223 137H274",
}
mouths = {
    "calm": path("M165 245Q200 266 235 245", w=9),
    "angry": path("M158 263Q185 221 243 250L239 267L166 269Z", white, 7),
    "confused": path("M169 257Q185 238 202 248T233 241", w=9),
    "sad": path("M169 264Q200 229 231 264", w=9),
    "surprised": oval(200, 258, 20, 25, ink) + oval(200, 271, 12, 8, red),
    "happy": path("M153 239Q202 249 247 239Q206 320 153 239Z", ink, 6)
    + path("M179 268Q199 254 224 268Q203 289 179 268Z", red, 0),
    "blink": path("M171 246H229", w=9),
}
faces = {}
for name, brow in brows.items():
    e = (
        gaze
        if name == "confused"
        else pair(path("M130 185Q158 163 185 185", w=10))
        if name in ("blink", "happy")
        else eyes
    )
    svg("characters/eyes/" + name, e)
    svg("characters/brows/" + name, path(brow, w=11))
    svg("characters/mouths/" + name, mouths[name])
    faces[name] = svg(
        "characters/expressions/" + name, e + path(brow, w=11) + mouths[name]
    )


def flag(code, mood, pose="wave", royal=False):
    raw = Path("flags/4x3/" + code + ".svg").read_text()
    raw = re.sub(
        r"<svg\b", '<svg x="87" y="109" width="226" height="169.5"', raw, count=1
    )
    body = (
        legs
        + arms[pose]
        + path("M84 106H316V282H84Z", white, 12)
        + raw
        + group(
            oval(200, 192, 105, 108, white).replace(
                "<ellipse", '<ellipse opacity=".25"'
            )
            + faces[mood],
            "translate(50 43) scale(.75)",
        )
    )
    if royal:
        body += group(crown, "translate(70 40) scale(.65)")
    svg("characters/flags/" + code + "-" + mood, body)


for code, mood, pose in [
    ("id", "happy", "wave"),
    ("gb", "confused", "idle"),
    ("nr", "surprised", "cheer"),
    ("nl", "angry", "point"),
    ("ar", "sad", "idle"),
    ("fr", "calm", "wave"),
    ("us", "blink", "idle"),
    ("at", "confused", "point"),
    ("at", "happy", "wave"),
    ("de", "calm", "idle"),
    ("de", "surprised", "wave"),
]:
    flag(code, mood, pose, code == "gb")
if len(sys.argv) > 1:
    flag(*sys.argv[1:])
person = (
    legs
    + arms["wave"]
    + path("M107 302Q100 196 157 189H243Q304 196 293 302Z", sea)
    + oval(200, 143, 91, 94, "#f3b87d", 8)
    + path(
        "M110 147Q65 49 160 37Q220 -7 271 52Q322 57 289 147L261 99Q192 74 139 120L121 152Z",
        "#473342",
    )
    + group(faces["calm"], "translate(64 30) scale(.68)")
)
svg("characters/presenter", person)
art(
    "speech",
    path(
        "M55 55H345Q380 55 380 90V230Q380 268 345 268H194L108 342L119 268H55Q20 268 20 230V90Q20 55 55 55Z",
        white,
    ),
)
art(
    "egg",
    path(
        "M200 44C119 44 61 213 99 292C129 373 268 373 301 292C339 213 281 44 200 44Z",
        "#fff2cc",
    )
    + path("M136 183Q148 128 181 105", w=19, line=white),
)
art(
    "splat",
    path(
        "M97 135Q28 -2 147 91T231 66Q233 10 271 123Q399 74 333 159Q274 205 359 260Q342 298 259 266Q245 383 195 308Q147 240 78 332Q35 332 91 243Q-7 222 68 186Z",
        white,
        5,
    )
    + oval(195, 191, 81, 69, sun, 7)
    + oval(176, 163, 29, 13, white)
    + oval(54, 81, 12, 18, white, 4)
    + oval(337, 312, 20, 12, white, 4),
)
art(
    "stamp",
    group(
        path("M23 123H377V277H23Z", w=13, line="#d33725")
        + path("M39 139H361V261H39Z", w=4, line="#d33725")
        + path("M146 197L186 232L254 165", w=25, line="#d33725"),
        "rotate(-13 200 200)",
    ),
)
art(
    "pointer",
    path("M35 306Q100 89 280 136L268 70L370 181L234 228L258 171Q122 134 35 306Z", sun),
)
art(
    "ship",
    path("M199 297V35M197 40L283 63L200 86", red)
    + path("M175 81L175 249H44Q137 181 175 81Z", white)
    + path("M219 105Q311 133 346 241L219 241Z", "#ffeccc")
    + path("M28 269H371L311 339H91Z", "#a14c31")
    + path("M75 303H325", w=13, line=sun)
    + path(
        "M22 335Q68 378 114 335Q160 378 206 335Q252 378 298 335Q344 378 378 335",
        w=18,
        line=sea,
    ),
)
art(
    "castle",
    path("M138 323V96L200 29L262 96V323Z", "#e6b575")
    + path("M121 106L200 24L279 106Z", red)
    + path(
        "M49 352V129H82V156H113V129H146V221H254V129H287V156H318V129H351V352Z", "#ffe1a8"
    )
    + path("M168 351V288Q200 246 232 288V351Z", "#815136")
    + path("M94 201V244M306 201V244M200 141V174", w=16),
)
art(
    "baguette",
    group(
        path(
            "M146 318Q132 135 156 63Q200 -8 244 63Q267 135 254 318Q200 416 146 318Z",
            "#efac49",
        )
        + path("M154 124L205 88M148 198L214 150M150 268L213 224", w=17, line="#fff0c5"),
        "rotate(39 200 200)",
    ),
)
art(
    "money",
    group(
        path("M36 110H364V290H36Z", "#64cb8d")
        + path("M58 130H342V270H58Z", w=5, line="#1c7752")
        + oval(200, 200, 57, 65, "#e3ffd9", 6)
        + path(
            "M221 169C173 143 164 202 199 200C242 198 225 265 174 228M200 146V251",
            w=10,
            line="#1c7752",
        )
        + oval(94, 200, 12, 12, ink)
        + oval(306, 200, 12, 12, ink),
        "rotate(-15 200 200)",
    ),
)
art(
    "bird",
    path(
        "M36 235L127 228Q215 158 250 105Q295 60 331 125L377 155L324 174Q284 317 134 277Z",
        white,
    )
    + path("M326 125L377 155L322 167Z", sun, 6)
    + oval(292, 131, 9, 10, ink)
    + path("M249 219Q221 67 46 63Q136 133 138 196Q191 251 249 219Z", "#a2c9dc")
    + path("M165 286L137 322M198 286L173 323", w=11, line="#e98b28"),
)
art(
    "guano",
    path(
        "M40 305Q56 213 105 227Q100 168 168 167Q241 162 188 84Q283 102 266 188Q336 182 323 248Q373 246 368 305Z",
        "#e5ddbf",
    )
    + path("M100 229Q169 245 215 212M168 170L223 157", w=12, line=white),
)
art(
    "plane",
    path(
        "M365 200Q349 164 245 175L130 35H91L151 178L87 188L45 136H18L40 200L18 264H45L87 212L151 222L91 365H130L245 225Q349 236 365 200Z",
        white,
    )
    + path("M312 182Q331 200 312 218M134 200H266", w=11)
    + path("M70 182V218", w=12, line=red),
)
art(
    "cannon",
    group(
        path("M43 161H353V245H43Q-2 203 43 161Z", "#446078")
        + path("M324 144H373V262H324Z", ink),
        "rotate(-20 185 200)",
    )
    + oval(146, 266, 83, 83, "#ae6940", 9)
    + oval(146, 266, 47, 47, "#e9b675", 9)
    + oval(146, 266, 13, 13, ink),
)


def texture(name, body):
    svg("textures/" + name, body, "0 0 1080 1920")


r = Random(1920)
texture(
    "blueprint",
    '<rect width="1080" height="1920" fill="#12365b"/>'
    + "".join(
        path(f"M{x} 0V1920", w=2 if x % 180 == 0 else 0.55, line="#56859d")
        for x in range(0, 1081, 36)
    )
    + "".join(
        path(f"M0 {y}H1080", w=2 if y % 180 == 0 else 0.55, line="#56859d")
        for y in range(0, 1921, 36)
    ),
)
texture(
    "vignette",
    '<defs><radialGradient id="v"><stop offset="0.44" stop-color="#000916" stop-opacity="0"/><stop offset="1" stop-color="#000916" stop-opacity=".62"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#v)"/>',
)
texture(
    "grain",
    '<g opacity=".18">'
    + "".join(
        oval(r.randrange(1080), r.randrange(1920), 1, 1, r.choice([white, ink]))
        for i in range(12000)
    )
    + "</g>",
)
texture(
    "stamp-wear",
    '<g opacity=".8">'
    + "".join(
        oval(
            r.randrange(1080),
            r.randrange(1920),
            r.randrange(1, 7),
            r.randrange(1, 3),
            white,
        )
        for i in range(3300)
    )
    + "</g>",
)
for name, tint, spread, n in [
    ("clouds", "#fffdfa", 240, 52),
    ("fog", "#d7e3e5", 700, 36),
    ("storm", "#132334", 430, 95),
]:
    texture(
        name,
        f'<defs><radialGradient id="a"><stop offset="0" stop-color="{tint}" stop-opacity=".56"/><stop offset="1" stop-color="{tint}" stop-opacity="0"/></radialGradient></defs>'
        + "".join(
            oval(
                r.randrange(1080),
                r.randrange(1920),
                r.randrange(spread // 2, spread),
                r.randrange(35, 185),
                "url(#a)",
            )
            for i in range(n)
        ),
    )
texture(
    "waves",
    '<g opacity=".4">'
    + "".join(
        path(
            f"M{r.randrange(-80, 1080)} {r.randrange(1920)}q20 -12 40 0t40 0t40 0",
            w=3,
            line="#b5ebef",
        )
        for i in range(230)
    )
    + "</g>",
)
texture(
    "parchment",
    '<defs><radialGradient id="a"><stop offset="0" stop-color="#fff2cd"/><stop offset=".74" stop-color="#ecd29a"/><stop offset="1" stop-color="#b38448"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#a)"/><g opacity=".13">'
    + "".join(
        oval(
            r.randrange(1080),
            r.randrange(1920),
            r.randrange(1, 8),
            r.randrange(1, 4),
            "#784e2e",
        )
        for _ in range(4800)
    )
    + "</g>",
)
