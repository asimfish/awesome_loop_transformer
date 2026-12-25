"""Draw the animated overview diagram, in a wide and a narrow version.

A glowing state passes through three layers, loops back, and leaves after the last pass.
The next-word scores sharpen on every pass, as they mostly do in real looped models. Without animation, or when the reader prefers
reduced motion, the picture shows the finished state.
"""
from html import escape

ALT = ("Animation: the input passes through the same three layers several times. "
       "The hidden state loops back each time, and the next-word prediction becomes more certain.")
PASSES = 4
WORDS = ["blue", "clear", "falling", "high"]
SCORES = [[.40, .34, .30, .27], [.55, .30, .23, .19], [.76, .20, .14, .11], [.95, .10, .06, .05]]
ENTER, FORWARD, BACK, LEAVE, REST = .6, 1.0, .75, .6, 2.6      # seconds
TOTAL = ENTER + PASSES * FORWARD + (PASSES - 1) * BACK + LEAVE + REST
FONT = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"


def starts():
    return [ENTER + n * (FORWARD + BACK) for n in range(PASSES)]


def keyframes(name, points):
    """points: (second, css) pairs. The first and last apply at the ends of the cycle."""
    rows = [(0, points[0][1])] + points + [(TOTAL, points[-1][1])]
    return f"@keyframes {name}{{" + "".join(f"{100 * t / TOTAL:.2f}%{{{css}}}" for t, css in rows) + "}"


def timing():
    """Animations shared by both versions: layers flash, counters light up, scores sharpen."""
    css = []
    for layer in range(3):
        points = []
        for t in starts():
            hit = t + FORWARD * (.2 + .3 * layer)
            points += [(hit - .16, "opacity:0"), (hit, "opacity:1"), (hit + .42, "opacity:0")]
        css.append(keyframes(f"flash{layer}", points) + f".flash{layer}{{animation:flash{layer} {TOTAL}s linear infinite}}")
    for n, t in enumerate(starts()):
        css.append(keyframes(f"pip{n}", [(t + .05, "opacity:.18"), (t + .3, "opacity:1"), (TOTAL - .5, "opacity:1"), (TOTAL - .05, "opacity:.18")])
                   + f".pip{n}{{animation:pip{n} {TOTAL}s linear infinite}}")
    for w in range(len(WORDS)):
        def shown(score):
            return f"transform:translateX({100 * (score - 1):.0f}%)"
        points = [(starts()[0], shown(0))]
        for n, t in enumerate(starts()):
            before = SCORES[n - 1][w] if n else 0
            points += [(t + FORWARD, shown(before)), (t + FORWARD + .45, shown(SCORES[n][w]))]
        points += [(TOTAL - .5, shown(SCORES[-1][w])), (TOTAL - .05, shown(0))]
        css.append(keyframes(f"bar{w}", points) + f".bar{w}{{{shown(SCORES[-1][w])};animation:bar{w} {TOTAL}s ease-in-out infinite}}")
    css.append("@keyframes flow{to{stroke-dashoffset:-48}}.flow{animation:flow 1.6s linear infinite}")
    css.append(".bar{transform-box:fill-box}")
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.state{display:none}}")
    return "".join(css)


def state(path, lengths):
    """The hidden state: a bright dot and a short trail that follow the whole route."""
    enter, forward, back, leave = lengths
    stops, where, now, clock = [(0, 0)], 0, 0, 0
    for n in range(PASSES):
        for length, seconds in ((enter if n == 0 else back, ENTER if n == 0 else BACK), (forward, FORWARD)):
            now, clock = now + length, clock + seconds
            stops.append((clock, now))
    now, clock = now + leave, clock + LEAVE
    stops += [(clock, now), (TOTAL, now)]
    times = ";".join(f"{t / TOTAL:.4f}" for t, _ in stops)
    places = ";".join(f"{p / now:.4f}" for _, p in stops)
    gone = clock / TOTAL
    out = []
    for n, (radius, opacity) in enumerate(((17, 1), (12, .55), (9, .35), (6, .2))):
        delay = f"{n * .055:.3f}s"
        out.append(f'<circle r="{radius}" fill="url(#state)" opacity="0"><animateMotion dur="{TOTAL}s" begin="{delay}" repeatCount="indefinite" '
                   f'calcMode="linear" keyTimes="{times}" keyPoints="{places}" path="{path}"/>'
                   f'<animate attributeName="opacity" dur="{TOTAL}s" begin="{delay}" repeatCount="indefinite" '
                   f'keyTimes="0;0.02;{gone - .02:.4f};{gone:.4f};1" values="0;{opacity};{opacity};0;0"/></circle>')
    return f'<g class="state">{"".join(out)}</g>'


def frame(width, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(ALT)}</title>
<style>{timing()}</style>
<defs>
<linearGradient id="night" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1d24"/><stop offset=".55" stop-color="#12303a"/><stop offset="1" stop-color="#0d2229"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#2f8f80" stop-opacity=".5"/><stop offset="1" stop-color="#2f8f80" stop-opacity="0"/></radialGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9fff5" stop-opacity=".42"/><stop offset=".5" stop-color="#63c7b2" stop-opacity=".2"/><stop offset="1" stop-color="#63c7b2" stop-opacity=".08"/></linearGradient>
<linearGradient id="lit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3d6" stop-opacity=".95"/><stop offset="1" stop-color="#ffb454" stop-opacity=".5"/></linearGradient>
<linearGradient id="track" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7ff0d6"/><stop offset="1" stop-color="#3fa793"/></linearGradient>
<linearGradient id="score" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffb454"/><stop offset="1" stop-color="#ffe0a3"/></linearGradient>
<radialGradient id="state"><stop offset="0" stop-color="#fffdf5"/><stop offset=".3" stop-color="#ffd98a"/><stop offset=".65" stop-color="#ffb454" stop-opacity=".45"/><stop offset="1" stop-color="#ffb454" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#8fd6c6" opacity=".13"/></pattern>
<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="{width}" height="{height}" rx="18" fill="url(#night)"/><rect width="{width}" height="{height}" rx="18" fill="url(#dots)"/>
<g font-family="{FONT}">
{body}
</g></svg>
'''


def loop_track(path):
    return (f'<path d="{path}" fill="none" stroke="#63c7b2" stroke-width="12" opacity=".5" filter="url(#glow)"/>'
            f'<path d="{path}" fill="none" stroke="url(#track)" stroke-width="5" stroke-linecap="round"/>'
            f'<path class="flow" d="{path}" fill="none" stroke="#f1fffb" stroke-width="2" stroke-dasharray="3 21" stroke-linecap="round" opacity=".85"/>')


def tokens(x, y, words, vertical=True):
    out = []
    for n, word in enumerate(words):
        cx, cy = (x, y + n * 42) if vertical else (x + n * 96, y)
        out.append(f'<rect x="{cx - 42}" y="{cy - 16}" width="84" height="32" rx="16" fill="#1d444f" stroke="#5fa99c" stroke-opacity=".7"/>'
                   f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" font-size="17" fill="#eafaf6">{word}</text>')
    return "".join(out)


def scores(x, y, width):
    out = []
    for n, word in enumerate(WORDS):
        cy, best = y + n * 30, n == 0
        out.append(f'<text x="{x}" y="{cy + 5}" font-size="16" font-weight="{700 if best else 400}" fill="{"#ffe0a3" if best else "#b9cfd0"}">{word}</text>'
                   f'<rect x="{x + 62}" y="{cy - 7}" width="{width}" height="14" rx="7" fill="#ffffff" opacity=".07"/>'
                   f'<clipPath id="slot{n}"><rect x="{x + 62}" y="{cy - 7}" width="{width}" height="14" rx="7"/></clipPath>'
                   f'<g clip-path="url(#slot{n})"><rect class="bar bar{n}" x="{x + 62}" y="{cy - 7}" width="{width}" height="14" rx="7" fill="{"url(#score)" if best else "#6fa9a5"}"/></g>')
    return "".join(out)


def pips(x, y):
    out = []
    for n, label in enumerate(("1", "2", "3", "r")):
        cx = x + (n - 1.5) * 38 + (8 if n == 3 else -4)
        out.append(f'<circle cx="{cx}" cy="{y}" r="13" fill="none" stroke="#63c7b2" stroke-opacity=".6"/>'
                   f'<g class="pip{n}"><circle cx="{cx}" cy="{y}" r="13" fill="#63c7b2"/><text x="{cx}" y="{y + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="#0b1d24">{label}</text></g>')
    return "".join(out)


def wide():
    left, right, line, top, bend = 372, 742, 232, 96, 34
    back = f"H{right + 14}a{bend} {bend} 0 0 0 {bend}-{bend}V{top + bend}a{bend} {bend} 0 0 0 -{bend}-{bend}H{left - 14}a{bend} {bend} 0 0 0 -{bend} {bend}V{line - bend}a{bend} {bend} 0 0 0 {bend} {bend}H{left}"
    curve = 3.14159 * bend / 2
    lengths = (left - 214, right - left, 28 + 4 * curve + 2 * (line - top - 2 * bend) + (right - left + 28), 838 - right)
    route = f"M214 {line}H{left}" + f"H{right}{back}" * (PASSES - 1) + f"H{right}H838"
    plates = []
    for n, x in enumerate((424, 540, 656)):
        shape = f'<rect x="-35" y="-76" width="70" height="152" rx="13" transform="translate({x} {line}) skewY(-13)"'
        plates.append(f'{shape} fill="url(#glass)" stroke="#c9fff1" stroke-opacity=".75" stroke-width="1.5"/>'
                      f'<g class="flash{n}" opacity="0">{shape} fill="url(#lit)" stroke="#fff3d6" stroke-width="2"/></g>'
                      f'<text x="{x}" y="{line + 108}" text-anchor="middle" font-size="16" fill="#cfe6e2">Layer {n + 1}</text>')
    body = f'''<ellipse cx="557" cy="{line - 30}" rx="330" ry="190" fill="url(#halo)"/>
<path d="M206 {line}H826" stroke="#7fa3a8" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/><path d="M826 {line - 8}L840 {line}L826 {line + 8}Z" fill="#7fa3a8"/>
{loop_track(f"M{right} {line}{back}")}
<text x="557" y="58" text-anchor="middle" font-size="25" font-weight="700" fill="#eafaf6">Same weights, <tspan fill="#7ff0d6">r times</tspan></text>
<path d="M{left - 6} {line - 11}L{left + 11} {line}L{left - 6} {line + 11}Z" fill="#7ff0d6" stroke="#7ff0d6" stroke-width="2" stroke-linejoin="round"/>
{pips(557, 128)}
<text x="124" y="{line - 82}" text-anchor="middle" font-size="16" font-weight="700" letter-spacing="1.5" fill="#8fd6c6">INPUT</text>{tokens(124, line - 42, ("The", "sky", "is"))}
{plates[0]}{plates[1]}{plates[2]}
{state(route, lengths)}
<text x="856" y="{line - 82}" font-size="16" font-weight="700" letter-spacing="1.5" fill="#8fd6c6">NEXT WORD</text>{scores(856, line - 46, 128)}
<text x="856" y="{line + 82}" font-size="14" fill="#9fbcbd">more certain with each pass</text>
<text x="557" y="388" text-anchor="middle" font-size="18" fill="#b9cfd0"><tspan fill="#eafaf6" font-weight="700">3</tspan> stored layers × <tspan fill="#7ff0d6" font-weight="700">r</tspan> loops = <tspan fill="#ffd98a" font-weight="700">3r</tspan> layers of computation</text>'''
    return frame(1100, 416, body)


def narrow():
    axis, first, last, far, bend = 196, 208, 430, 372, 30
    back = f"V{last + 10}a{bend} {bend} 0 0 0 {bend} {bend}H{far - bend}a{bend} {bend} 0 0 0 {bend}-{bend}V{first - 20}a{bend} {bend} 0 0 0 -{bend}-{bend}H{axis + bend}a{bend} {bend} 0 0 0 -{bend} {bend}V{first}"
    curve = 3.14159 * bend / 2
    lengths = (first - 104, last - first, 10 + 20 + 4 * curve + 2 * (far - axis - 2 * bend) + (last + 10 - (first - 20)), 520 - last)
    route = f"M{axis} 104V{first}" + f"V{last}{back}" * (PASSES - 1) + f"V{last}V520"
    plates = []
    for n, y in enumerate((242, 319, 396)):
        shape = f'<rect x="-92" y="-22" width="184" height="44" rx="12" transform="translate({axis} {y}) skewX(-24)"'
        plates.append(f'{shape} fill="url(#glass)" stroke="#c9fff1" stroke-opacity=".75" stroke-width="1.5"/>'
                      f'<g class="flash{n}" opacity="0">{shape} fill="url(#lit)" stroke="#fff3d6" stroke-width="2"/></g>'
                      f'<text x="82" y="{y + 6}" text-anchor="end" font-size="17" fill="#cfe6e2">Layer {n + 1}</text>')
    body = f'''<ellipse cx="220" cy="320" rx="240" ry="230" fill="url(#halo)"/>
<path d="M{axis} 98V512" stroke="#7fa3a8" stroke-width="2.5" stroke-dasharray="1 9" stroke-linecap="round"/><path d="M{axis - 8} 510L{axis} 524L{axis + 8} 510Z" fill="#7fa3a8"/>
{loop_track(f"M{axis} {last}{back}")}
<path d="M{axis - 11} {first - 8}L{axis} {first + 9}L{axis + 11} {first - 8}Z" fill="#7ff0d6" stroke="#7ff0d6" stroke-width="2" stroke-linejoin="round"/>
<text x="58" y="42" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8fd6c6">INPUT</text>{tokens(100, 74, ("The", "sky", "is"), vertical=False)}
{plates[0]}{plates[1]}{plates[2]}
{state(route, lengths)}
<text x="428" y="300" text-anchor="middle" font-size="20" font-weight="700" fill="#eafaf6">Same</text><text x="428" y="325" text-anchor="middle" font-size="20" font-weight="700" fill="#eafaf6">weights,</text><text x="428" y="352" text-anchor="middle" font-size="20" font-weight="700" fill="#7ff0d6">r times</text>
<text x="100" y="556" font-size="15" font-weight="700" letter-spacing="1.5" fill="#8fd6c6">NEXT WORD</text>{scores(100, 588, 230)}
<text x="100" y="712" font-size="15" fill="#9fbcbd">more certain with each pass</text>
<text x="240" y="762" text-anchor="middle" font-size="18" fill="#b9cfd0"><tspan fill="#eafaf6" font-weight="700">3</tspan> layers × <tspan fill="#7ff0d6" font-weight="700">r</tspan> loops = <tspan fill="#ffd98a" font-weight="700">3r</tspan> layers of computation</text>'''
    return frame(480, 792, body)
