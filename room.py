#!/usr/bin/env python3
"""Draws the room in README.md and applies visitors' systemctl commands.

  room.py render             redraw assets/ and README.md from state.json
  room.py process OUT.json   apply commands from open issues, then render;
                             OUT.json lists the replies to post after pushing
  room.py reply OUT.json     comment on and close the handled issues
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
REPO = os.environ.get("GITHUB_REPOSITORY", "rjnmav/rjnmav")
UNITS = {
    "moon": "Night outside. Stop it for daylight",
    "lamp": "The desk lamp",
    "rain": "Weather for debugging",
    "robot": "Patrols the floor, a nod to ROBOCON 2023",
    "conveyor": "Camera inspects parts, like my day job",
    "penguin": "Dances. Critical dependency",
}
COMMAND = re.compile(r"systemctl (start|stop|restart) ([a-z]+)\.service", re.ASCII)
MONO = "ui-monospace,SFMono-Regular,'DejaVu Sans Mono',Menlo,Consolas,monospace"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def text(x, y, s, fill, size=12, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" {extra}>{escape(s)}</text>'


def window(night, rain):
    out = [rect(42, 58, 216, 196, "#c08a5a", 6), '<g clip-path="url(#pane)">']
    out.append(rect(52, 68, 196, 176, "url(#night)" if night else "url(#day)"))
    if night:
        for i, (x, y) in enumerate([(70, 90), (98, 122), (120, 84), (150, 132), (172, 92), (84, 156), (234, 142)]):
            out.append(f'<circle class="star" style="animation-delay:{i * .5}s" cx="{x}" cy="{y}" r="1.6" fill="#fff"/>')
        out.append('<circle cx="210" cy="104" r="19" fill="#ffeec2"/><circle cx="204" cy="99" r="4" fill="#e8d29c"/><circle cx="216" cy="110" r="3" fill="#e8d29c"/>')
    else:
        out.append('<circle cx="206" cy="106" r="21" fill="#ffd34e"/>')
        out.append('<g class="cloud" fill="#fff"><circle cx="92" cy="112" r="12"/><circle cx="108" cy="106" r="16"/><circle cx="126" cy="113" r="11"/></g>')
    for i, (x, h) in enumerate([(52, 58), (82, 84), (110, 48), (138, 72), (170, 54), (200, 90), (226, 62)]):
        out.append(rect(x, 244 - h, 30, h, "#1b2145" if night else "#7f9fc4"))
        for k in range(h // 18):
            lit = night and (i * 3 + k * 5) % 4 != 0
            out.append(rect(x + 6 + (k % 2) * 11, 250 - h + k * 16, 5, 7, "#ffcf6b" if lit else ("#2b3364" if night else "#a9c2de")))
    if rain:
        out.append(rect(52, 68, 196, 176, "#26304f", 0, 'opacity=".4"'))
        for i in range(34):
            out.append(f'<line class="drop" style="animation-delay:-{i * .137 % .9:.2f}s" x1="{54 + i * 37 % 196}" y1="50" x2="{51 + i * 37 % 196}" y2="64" stroke="#b9d8ff" stroke-width="1.6"/>')
    out.append("</g>")
    out += [rect(147, 68, 6, 176, "#c08a5a"), rect(52, 150, 196, 6, "#c08a5a"), rect(34, 252, 232, 10, "#d9a26d", 3)]
    return out


def desk(units):
    out = [rect(306, 312, 14, 104, "#6d4630"), rect(620, 312, 14, 104, "#6d4630")]
    out += [rect(290, 300, 360, 14, "#a86f48", 4)]
    out += [rect(458, 276, 24, 18, "#2a2f45"), rect(434, 292, 72, 8, "#353b55", 3)]
    out += [rect(366, 160, 208, 122, "#2a2f45", 8), rect(374, 168, 192, 106, "#0c1220", 3)]
    out += [
        text(384, 188, "$ systemctl status rajan", "#d8e0f0", 11),
        text(384, 207, "● rajan.service", "#5ee08f", 11),
        text(384, 224, "  active (running)", "#5ee08f", 11),
        text(384, 241, "  Memory: no leaks", "#8f9bb8", 11),
        text(384, 260, "$", "#d8e0f0", 11),
        rect(396, 250, 7, 12, "#d8e0f0", 0, 'class="blink"'),
        rect(518, 292, 26, 8, "#d8dce8", 2),
    ]
    on = units["lamp"]
    out.append('<path d="M612 300 V252 L592 224" fill="none" stroke="#e8b04a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(rect(594, 294, 36, 6, "#e8b04a", 3))
    out.append('<path d="M598 212 L574 234 L604 240 Z" fill="#e8b04a" stroke="#e8b04a" stroke-width="5" stroke-linejoin="round"/>')
    if on:
        out.append('<path d="M576 237 L540 300 H622 L602 241 Z" fill="#ffe29a" opacity=".42"/><ellipse cx="588" cy="240" rx="11" ry="4" fill="#fff6d6"/>')
    dance = units["penguin"]
    out.append(f'<g transform="translate(330 300)"><g class="{"dance" if dance else ""}">')
    out.append('<ellipse cx="-9" cy="-2" rx="9" ry="4" fill="#f5a623"/><ellipse cx="9" cy="-2" rx="9" ry="4" fill="#f5a623"/>'
               '<ellipse cx="0" cy="-26" rx="20" ry="25" fill="#171b2b"/><ellipse cx="0" cy="-20" rx="13" ry="18" fill="#f6f7fb"/>'
               '<circle cx="0" cy="-54" r="15" fill="#171b2b"/><ellipse cx="-5" cy="-54" rx="5" ry="6" fill="#f6f7fb"/><ellipse cx="5" cy="-54" rx="5" ry="6" fill="#f6f7fb"/>')
    if dance:
        out.append('<circle cx="-4" cy="-54" r="2" fill="#111"/><circle cx="4" cy="-54" r="2" fill="#111"/>')
    else:
        out.append('<path d="M-8 -53 h6 M2 -53 h6" stroke="#111" stroke-width="2"/>')
    out.append('<path d="M-6 -48 H6 L0 -41 Z" fill="#f5a623"/><path d="M-19 -34 L-29 -18 M19 -34 L29 -18" stroke="#171b2b" stroke-width="7" stroke-linecap="round"/></g></g>')
    if dance:
        out.append(text(296, 236, "♪", "#ff8fc7", 20, 'class="note"') + text(348, 226, "♫", "#7fd6ff", 18, 'class="note" style="animation-delay:-1.2s"'))
    else:
        out.append(text(312, 220, "z z", "#9aa6c8", 13))
    return out


def shelf():
    out = [rect(692, 158, 226, 9, "#a86f48", 3)]
    x = 702
    for w, h, color, label in [(25, 74, "#d8576b", "D-BUS"), (22, 64, "#3f88c5", "C++"), (29, 80, "#f0a03c", "PYTHON"), (22, 62, "#4bb58a", "GIL"), (26, 72, "#8a6fd1", "IEEE")]:
        out.append(rect(x, 158 - h, w, h, color, 2))
        out.append(f'<text transform="translate({x + w / 2 + 4} 151) rotate(-90)" fill="#fff" font-size="11" font-weight="700">{label}</text>')
        x += w + 3
    out.append(rect(866, 134, 34, 24, "#d97d54", 4))
    out.append('<path d="M883 136 C862 122 866 102 874 98 C882 108 884 120 883 136 C884 116 892 104 902 102 C906 116 898 130 883 136" fill="#4bb58a"/>')
    return out


def conveyor(on):
    out = [rect(806, 196, 10, 26, "#59617f"), rect(784, 220, 54, 30, "#39405c", 5), rect(800, 250, 22, 10, "#1c2136", 2)]
    out.append(f'<circle cx="828" cy="230" r="3.5" fill="{"#5ee08f" if on else "#59617f"}"/>')
    if on:
        out.append('<path class="scan" d="M804 260 L776 338 H846 L818 260 Z" fill="#ff5d73"/>')
    out.append('<g clip-path="url(#belt)">')
    # Five parts one belt-step apart; stepping the group makes a seamless loop.
    out.append(f'<g class="{"parts" if on else ""}">')
    for x in range(599, 960, 70):
        out.append(rect(x, 314, 36, 24, "#aab4cc", 3) + f'<circle cx="{x + 10}" cy="326" r="4" fill="#59617f"/><circle cx="{x + 26}" cy="326" r="4" fill="#59617f"/>')
    out.append("</g></g>")
    out.append(rect(686, 338, 236, 20, "#2a2f45", 10))
    for x in range(698, 920, 30):
        out.append(f'<g transform="translate({x} 348)"><g class="{"spin" if on else ""}"><circle r="6.5" fill="#6b7492"/><path d="M-5 0H5" stroke="#2a2f45" stroke-width="2"/></g></g>')
    out += [rect(706, 358, 10, 58, "#39405c"), rect(890, 358, 10, 58, "#39405c")]
    out.append(rect(856, 268, 58, 24, "#0c1220", 4))
    out.append(text(885, 285, "PASS" if on else "IDLE", "#5ee08f" if on else "#8f9bb8", 13, 'text-anchor="middle" font-weight="700"' + (' class="pass"' if on else "")))
    return out


def robot(on):
    eye = "#6ff0ff" if on else "#4a5270"
    return [f'<g transform="translate({90 if on else 180} 0)"><g class="{"drive" if on else ""}">',
            '<ellipse cx="0" cy="466" rx="36" ry="5" fill="#000" opacity=".25"/>',
            '<path d="M0 402 V390" stroke="#c9d1e6" stroke-width="3"/>', f'<circle class="{"blink" if on else ""}" cx="0" cy="387" r="4" fill="{"#ff5d73" if on else "#59617f"}"/>',
            rect(-24, 402, 48, 28, "#e4e9f5", 8), rect(-17, 408, 34, 15, "#151a2c", 6),
            f'<circle cx="-8" cy="415.500" r="3.500" fill="{eye}"/><circle cx="8" cy="415.500" r="3.500" fill="{eye}"/>',
            rect(-30, 432, 60, 22, "#f0713c", 6), text(0, 447, "PID 1", "#fff", 11, 'text-anchor="middle" font-weight="700"'),
            '<circle cx="-18" cy="457" r="9" fill="#1c2136"/><circle cx="18" cy="457" r="9" fill="#1c2136"/><circle cx="-18" cy="457" r="3" fill="#8f9bb8"/><circle cx="18" cy="457" r="3" fill="#8f9bb8"/>', "</g></g>"]


def room_svg(state):
    u = state["units"]
    night, lamp = u["moon"], u["lamp"]
    wall, floor = ("#30305a", "#503650") if night else ("#8fb7c9", "#c08f6c")
    active = sum(u.values())
    desc = "; ".join(f"{k}.service {'active' if v else 'inactive'}" for k, v in u.items())
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 520" width="960" height="520" role="img" font-family="{MONO}">',
           f"<title>Rajan's room, where every object is a systemd service</title><desc>{desc}</desc>",
           """<style>
text{white-space:pre}
.star{animation:tw 3s ease-in-out infinite}.blink{animation:bl 1.1s steps(1) infinite}
.drop{animation:fall .9s linear infinite}.cloud{animation:cloud 16s ease-in-out infinite alternate}
.dance{animation:dance .9s ease-in-out infinite alternate}.note{animation:note 2.4s ease-out infinite}
.parts{animation:belt 2.4s linear infinite}.spin{animation:spin 1.4s linear infinite}
.scan{opacity:.18;animation:scan 2.4s linear infinite}.pass{animation:pass 2.4s linear infinite}
.drive{animation:drive 18s ease-in-out infinite alternate}.neon{animation:neon 9s linear infinite}
@keyframes tw{50%{opacity:.2}}@keyframes bl{50%{opacity:0}}
@keyframes fall{to{transform:translate(-40px,210px)}}@keyframes cloud{to{transform:translateX(46px)}}
@keyframes dance{from{transform:rotate(-9deg)}50%{transform:translateY(-7px)}to{transform:rotate(9deg)}}
@keyframes note{from{opacity:0;transform:translateY(12px)}30%{opacity:1}to{opacity:0;transform:translateY(-24px)}}
@keyframes belt{to{transform:translateX(70px)}}@keyframes spin{to{transform:rotate(360deg)}}
@keyframes scan{0%,38%,62%,100%{opacity:.12}50%{opacity:.6}}@keyframes pass{0%,45%{opacity:.35}55%,90%{opacity:1}}
@keyframes drive{to{transform:translateX(760px)}}
@keyframes neon{0%,91%,94%,97%,100%{opacity:1}92.5%,95.5%{opacity:.55}}
""" + REDUCED + "</style>",
           '<defs><linearGradient id="night" x2="0" y2="1"><stop stop-color="#0d1238"/><stop offset="1" stop-color="#45407f"/></linearGradient>'
           '<linearGradient id="day" x2="0" y2="1"><stop stop-color="#69bdf0"/><stop offset="1" stop-color="#d6f0ff"/></linearGradient>'
           '<radialGradient id="glow"><stop stop-color="#ffd98a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
           '<filter id="blur" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="7"/></filter>'
           '<clipPath id="pane"><rect x="52" y="68" width="196" height="176"/></clipPath><clipPath id="belt"><rect x="690" y="300" width="228" height="40"/></clipPath>'
           '<clipPath id="card"><rect width="960" height="520" rx="14"/></clipPath></defs><g clip-path="url(#card)">',
           rect(0, 0, 960, 400, wall), rect(0, 400, 960, 90, floor), rect(0, 394, 960, 8, "#231f3d" if night else "#f2e6d8")]
    out.append(f'<ellipse cx="470" cy="452" rx="250" ry="25" fill="{"#7a4a72" if night else "#d9695f"}"/><ellipse cx="470" cy="452" rx="215" ry="18" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="2" stroke-dasharray="10 8"/>')
    if lamp:
        out.append(f'<circle cx="588" cy="255" r="230" fill="url(#glow)" opacity="{1 if night else .45}"/>')
    out += window(night, u["rain"]) + shelf() + desk(u) + conveyor(u["conveyor"]) + robot(u["robot"])
    if night and not lamp:
        out.append(rect(0, 0, 960, 490, "#080a20", 0, 'opacity=".42"'))
    name = 'x="470" y="92" text-anchor="middle" font-size="44" font-weight="700" letter-spacing="3"'
    ink, halo = ("#ffd9ee", "#ff3fa4") if night else ("#ffffff", "#c2256f")
    out.append(f'<g class="neon"><text {name} fill="{halo}" filter="url(#blur)">RAJAN PANCHAL</text><text {name} fill="{ink}">RAJAN PANCHAL</text></g>')
    out.append(text(470, 124, "I make Linux boxes and cameras behave", "#c9d1f5" if night else "#1c3344", 14, 'text-anchor="middle"'))
    out.append(rect(0, 490, 960, 30, "#0c1220"))
    j = state["journal"]
    last = f"last command: {j[0]['user']} {j[0]['verb']} {j[0]['unit']}.service" if j else "waiting for the first visitor command"
    out.append(text(18, 510, f"● {active} of {len(u)} units active", "#5ee08f", 13))
    out.append(text(942, 510, last, "#a9b4d0", 13, 'text-anchor="end"'))
    return "\n".join(out) + "</g></svg>\n"


def status_svg():
    G, W, D, Y, B = "#5ee08f", "#e2e8f5", "#8f9bb8", "#ffcf6b", "#7fd6ff"
    lines = [
        [("rajan@github", G), (":~$ ", D), ("systemctl status rajan.service", W)],
        [("● ", G), ("rajan.service", W), (" - Talks to systemd over D-Bus so you don't have to", D)],
        [("     Loaded: ", D), ("loaded (/etc/gujarat/rajan.service; ", W), ("enabled", G), ("; preset: curious)", W)],
        [("     Active: ", D), ("active (running)", G), (" on Linux for 6+ years", W)],
        [("      Tasks: ", D), ("4 threads and an observer keeping them honest", W)],
        [("     Memory: ", D), ("flat for weeks ", W), ("(it wasn't always)", Y)],
        [("     CGroup: ", D), ("/rajan.slice", W)],
        [("             ├─", D), ("servicedeck", B), ("      manage systemd here, or on any box over SSH", W)],
        [("             ├─", D), ("inspection", B), ("       cameras + PLCs + Jetsons on factory floors", W)],
        [("             ├─", D), ("docker-handbook", B), ("  containers, from namespaces up", W)],
        [("             └─", D), ("side-quests", B), ("      robots, an IEEE paper, this room", W)],
        [],
        [("journal: ", D), ("saved a second per image. Spent them all on this README.", Y)],
    ]
    h = 62 + len(lines) * 23
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {h}" width="960" height="{h}" role="img" font-family="{MONO}" font-size="15">',
           "<title>systemctl status rajan.service: active (running)</title>",
           "<style>text{white-space:pre}.l{animation:in .35s ease-out backwards}.b{animation:bl 1.1s steps(1) infinite}@keyframes in{from{opacity:0;transform:translateY(5px)}}@keyframes bl{50%{opacity:0}}" + REDUCED + "</style>",
           rect(.5, .5, 959, h - 1, "#0c1220", 14, 'stroke="#2a3350"'),
           '<circle cx="24" cy="21" r="6" fill="#ff5d73"/><circle cx="44" cy="21" r="6" fill="#ffcf6b"/><circle cx="64" cy="21" r="6" fill="#5ee08f"/>']
    for i, spans in enumerate(lines):
        if spans:
            body = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in spans)
            out.append(f'<text class="l" style="animation-delay:{i * .16:.2f}s" x="24" y="{58 + i * 23}" xml:space="preserve">{body}</text>')
    out.append(rect(24, 47 + len(lines) * 23 - 10, 9, 15, "#e2e8f5", 0, 'class="b"'))
    return "\n".join(out) + "</svg>\n"


def readme(state):
    rows = []
    for name, about in UNITS.items():
        on = state["units"][name]
        verb = "stop" if on else "start"
        title = quote(f"systemctl {verb} {name}.service")
        body = quote("Press Create and the room will change in about a minute.")
        link = f"https://github.com/{REPO}/issues/new?title={title}&body={body}"
        rows.append(f"| {'🟢 active' if on else '⚫ inactive'} | `{name}.service` | {about} | [**{'■ stop' if on else '▶ start'}**]({link}) |")
    journal = [f"- `{e['time']}` [{e['user']}](https://github.com/{e['user']}) ran `systemctl {e['verb']} {e['unit']}.service`" for e in state["journal"][:5]]
    if not journal:
        journal = ["- `-- No entries --` Yours could be the first."]
    values = {"rev": str(state["revision"]), "units": "\n".join(rows), "journal": "\n".join(journal)}
    page = (ROOT / "README.template.md").read_text()
    for key, value in values.items():
        page = page.replace("{{" + key + "}}", value)
    return page


def render(state):
    (ROOT / "assets/room.svg").write_text(room_svg(state))
    (ROOT / "assets/status.svg").write_text(status_svg())
    (ROOT / "README.md").write_text(readme(state))


def apply(state, title, user):
    """Apply one command and return the reply, or None if it isn't a command."""
    match = COMMAND.fullmatch(title.strip())
    if not match or not re.fullmatch(r"[A-Za-z0-9-]+", user):
        return None
    verb, unit = match.groups()
    if unit == "rajan":
        return "Failed: rajan.service has `RefuseManualStop=yes`. Nice try, though."
    if unit not in UNITS:
        return f"Unit {unit}.service could not be found. The ones you can control are listed on the profile."
    state["units"][unit] = verb != "stop"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    state["journal"] = [{"time": now, "user": user, "verb": verb, "unit": unit}, *state["journal"]][:20]
    state["revision"] += 1
    result = "inactive (dead)" if verb == "stop" else "active (running)"
    return f"`{unit}.service` is now **{result}**. [See the room](https://github.com/{REPO.split('/')[0]})"


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def main():
    state = json.loads((ROOT / "state.json").read_text())
    mode = sys.argv[1] if len(sys.argv) > 1 else "render"
    if mode == "render":
        render(state)
    elif mode == "process":
        # Handle every open command, so runs dropped by the concurrency group lose nothing.
        issues = json.loads(gh("api", f"repos/{REPO}/issues?state=open&sort=created&direction=asc&per_page=100"))
        replies = []
        for issue in issues:
            if "pull_request" in issue:
                continue
            reply = apply(state, issue["title"], issue["user"]["login"])
            if reply:
                replies.append({"number": issue["number"], "body": reply})
        (ROOT / "state.json").write_text(json.dumps(state, indent=2) + "\n")
        render(state)
        Path(sys.argv[2]).write_text(json.dumps(replies))
    elif mode == "reply":
        for r in json.loads(Path(sys.argv[2]).read_text()):
            gh("issue", "close", str(r["number"]), "--repo", REPO, "--comment", r["body"])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
