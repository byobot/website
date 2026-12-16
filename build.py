"""Fill index.html with the turtle, wordmark and colors from byobot's mascot.json."""
import json
import sys


def runs(rows, colors):
    paths = {}
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            c, start = row[x], x
            while x < len(row) and row[x] == c:
                x += 1
            if c in colors:
                paths.setdefault(c, []).append(f"M{start} {y}h{x - start}v1h{start - x}z")
    return {c: "".join(p) for c, p in paths.items()}


def svg(cls, rows, body, label=None):
    """Wrap paths in an svg whose box hugs the drawn pixels, so edges line up on the page."""
    ys = [y for y, r in enumerate(rows) if any(c != "." for c in r)]
    xs = [x for x in range(len(rows[0])) if any(r[x] != "." for r in rows)]
    box = f"{xs[0]} {ys[0]} {xs[-1] - xs[0] + 1} {ys[-1] - ys[0] + 1}"
    a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{box}" shape-rendering="crispEdges" {a11y}>{body}</svg>'


def main(mascot_path, template_path, out_path):
    m = json.load(open(mascot_path))
    hex_of = {k: v["hex"] for k, v in m["palette"].items()}
    ex, ey = m["eyes_at"]
    grid = [list(r) for r in m["grid"]]

    def face(name):
        rows = [["."] * len(grid[0]) for _ in grid]
        for dy, r in enumerate(m["faces"][name]):
            for dx, c in enumerate(r):
                rows[ey + dy][ex + dx] = c
                grid[ey + dy][ex + dx] = "#"
        return runs(rows, "p").get("p", "")

    eyes = {name: face(name) for name in ("idle", "sleeping")}
    body = "".join(f'<path fill="{hex_of[c]}" d="{d}"/>' for c, d in runs(grid, hex_of).items())
    body += '<g class="eyes">' + "".join(f'<path class="{name}" fill="{hex_of["p"]}" d="{d}"/>' for name, d in eyes.items()) + "</g>"

    mark = m["wordmark"]
    ink, white = hex_of["#"], hex_of["w"]
    colors = (f":root{{color-scheme:light dark;--bg:{white};--fg:{ink};--accent:{m['accent']['light']};--pink:{m['accent']['light']};--on-pink:{white}}}"
              f"@media(prefers-color-scheme:dark){{:root{{--bg:{ink};--fg:{white};--accent:{m['accent']['dark']}}}}}")
    page = (open(template_path).read()
            .replace("{{colors}}", colors)
            .replace("{{turtle}}", svg("turtle", grid, body))
            .replace("{{wordmark}}", svg("wordmark", mark, f'<path fill="currentColor" d="{runs(mark, "#")["#"]}"/>', "byobot")))
    open(out_path, "w").write(page)


if __name__ == "__main__":
    main(*sys.argv[1:])
