"""Builds the static pages of penidelema.com.

Every page shares one frame (the two top corners, the foot, scripts). Content lives in the
lists below; "{p}" in content is replaced with the relative path to the site root. Run
`python3 tools/build.py` from the repository root, then commit the generated .html files:
GitHub Pages serves them as they are.

Design: as quiet as /anarchitecture. White ground, black Arial at one small size, grey
for what is secondary. Nothing big, nothing bold. The name sits in the top-left corner,
the rooms in the top-right, and the foot stays fixed along the bottom of the screen.

  Home         the signature, alone, and nothing else.
  A room       like Jia Yi Gu's site: the room's name in a left column, and down the right
               a paragraph for each piece of work, with a plain link on to its own page.
  A project    its title, a few facts in grey, the text, and large pictures underneath.
  Leadership   word for word from the resume.
  Photography  a list of projects; each one is a slide deck that runs from edge to edge
               of the screen, its title in the top-left, its pictures scrolled through.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from logo import LOGO  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
YEAR = 2026
ROOMS = [("experience", "Experience"), ("reading", "Reading"), ("photography", "Photography"),
         ("leadership", "Leadership"), ("journal", "Journal"), ("plus", "+")]
ROOM_NAME = dict(ROOMS)
# Old addresses, kept so links already out in the world still arrive.
MOVED = {"looking": "photography", "hosting": "leadership", "making": "experience",
         "making/kreios": "experience/kreios", "making/e80": "experience/e80",
         "making/northstar": "experience/northstar"}


def img(src, alt, w, h, lazy=True):
    load = ' loading="lazy"' if lazy else ""
    return f'<img src="{{p}}assets/img/{src}" alt="{alt}" width="{w}" height="{h}"{load} decoding="async">'


def signature(cls):
    """The signature as a drawing: two pen strokes."""
    paths = "".join(f'<path d="{d}" class="s{k}"/>' for k, d in enumerate(LOGO))
    return f'<svg class="{cls}" viewBox="0 0 654 724" aria-hidden="true" focusable="false">{paths}</svg>'


# ---------- The rooms ----------
# Each entry: (title, link or None, facts in grey, paragraph, picture or None).
# A picture is (file, alt, width, height).
PIC = {
    "kreios": ("kreios.jpg", "The Kreios Space test hall seen from above: two steel vacuum chambers and workbenches", 1800, 1350),
    "e80": ("e80-render.png", "A drawing of the E80 robot: a square PVC frame with an orange float and a blue electronics box", 614, 407),
    "northstar": ("northstar.jpg", "The electron beam accelerator at NorthStar on its delivery day", 2000, 1333),
    "labor": ("quarry-walk.jpg", "The residency group in hard hats and orange vests walking across a sand quarry", 1320, 977),
}

EXPERIENCE_INTRO = (
    "<p>Most of what I have built has had to work somewhere unforgiving: inside a vacuum chamber, "
    "at the bottom of a mine shaft, fifteen centimetres under the sea at Dana Point, beside the beam of "
    "an electron accelerator. Each of those places sets its own terms, and the part of engineering I "
    "like best is the time spent learning them before anything is cut or soldered.</p>"
    "<p>Every project below has a page of its own with the longer account, the drawings and the photographs.</p>")

EXPERIENCE = [
    ("Engineering", [
        ("Sensing an electron beam", "experience/northstar/",
         "NorthStar Radioisotopes, Ltd. · Sponsored project · 09/26 – Present",
         "An electron beam has a shape, and inside NorthStar's radioisotope accelerator nobody can stand "
         "beside it to look. I am designing, fabricating and integrating the autonomous system that will "
         "look for them, from inside the machine, where each of the thirty-odd parts I have drawn has to "
         "hold up in high vacuum and every material has first been modelled in FLUKA, CERN's code for "
         "particles passing through matter.", PIC["northstar"]),
        ("Test hardware for plasma thrusters", "experience/kreios/",
         "Kreios Space · Assembly, Integration, and Test Engineering Intern · 05/26 – 07/26",
         "A plasma thruster is tested in a room that stands in for space, and at Kreios Space I spent the "
         "summer of 2026 building what that room was missing: a flow-rate control panel for three noble "
         "gases, better test racks, and three supports for sensing systems inside the chamber. I also ran "
         "impedance tests and plasma diagnostics, and wrote the lab's first record of tests that had always "
         "gone unrecorded.", PIC["kreios"]),
    ]),
    ("Technical projects", [
        ("A robot that floated", "experience/e80/",
         "Engineering 80, Harvey Mudd · Spring 2026 · With Emily Bersin, Anna Chen and TJ Kidd",
         "Four of us built a surface robot, a floating box of PVC pipe with six motors, to measure the sea "
         "at five points off Baby Beach in Dana Point. It floated, kept to its path and logged every sample, "
         "and two of its three sensors still got the water wrong, for a reason that turned out to be the "
         "most useful thing the project taught me.", PIC["e80"]),
        ("A winch for a mine shaft", "experience/winch/",
         "Engineering project with an HMC alumnus · 01/25 – 06/25",
         "Six hundred feet is a long way to lower anything on four hundred dollars. I designed and built a "
         "collapsible, motorized winch that carries a sensor payload, with gas sensors and live video, more "
         "than six hundred feet down a mine shaft.", None),
        ("Two underwater vehicles", "experience/muddsub/",
         "MuddSub · Two Autonomous Underwater Vehicles · 01/24 – Present",
         "With MuddSub I take two autonomous underwater vehicles out into the ocean, running on "
         "Arduino-based control and carrying their own sensors, and bring their data back to analyse and "
         "present in MATLAB.", None),
        ("Rockets, flown first on a screen", "experience/rocketry/",
         "Mudd Advanced Rocketry Club · Structures and Simulations Team Member · 09/24 – Present",
         "Before a rocket of ours leaves the ground it has already flown in OpenRocket and been loaded in "
         "MATLAB, and I lead those simulations of flight dynamics and stress. In June 2025 we competed at "
         "FAR-Unlimited, where I earned my Level 1 certification in high-power rocketry.", None),
    ]),
    ("Design for people", [
        ("People and animals", "experience/human-animal/",
         "“Designing for the Human Animal Experience” · Sponsored project with The Salvation Army · 02/25 – Present",
         "The Salvation Army is building a new Center of Hope in Anaheim, and part of it will be given over "
         "to animals. With the CARI Center, I use human-centred design to work out what those animal-therapy "
         "spaces should be for people recovering from homelessness and addiction.", None),
        ("Alumni and students", None,
         "Human-centred design, with Pomona College · 2025",
         "Designing better ways for alumni and students across the Claremont Colleges to meet.", None),
    ]),
]

READING_INTRO = (
    "<p>I read buildings, materials and archives the way art history taught me to read pictures: slowly, "
    "and with the thing itself in front of me wherever I can get it there.</p>"
    "<p>Each piece of research below has a page of its own.</p>")

READING = [
    ("Research", [
        ("The materials of a region", "reading/bioregional/",
         "LA Bureau of Resources · Founding Research Fellow, under Prof. Jia Yi Gu · 08/26 – Present",
         "Every building is made of somewhere, and in Los Angeles hardly anyone can say where. After a "
         "residency at Atelier LUMA in Arles, spent in quarries of limestone and sand, I helped found LABoR, "
         "a bioregional materials initiative for Southern California, and co-designed with Professor Gu a "
         "method for mapping the region's material streams, suppliers and craftspeople.", PIC["labor"]),
        ("An archive of voices", "reading/archive/",
         "Comparative Literature Research · Under Humanities Chair Prof. Isabel Balseiro · 02/25 – Present",
         "An archive is only as good as the way into it. With Professor Isabel Balseiro I built, and still "
         "keep, a digital archive of more than 3,000 documents and over 120 hours of interviews, and I have "
         "edited and proofread three books along the way.", None),
    ]),
    ("Art history", [
        ("Anarchitecture", "anarchitecture/",
         "Installation plan for the Benton Museum of Art · 2026",
         "Gutter Space: Anarchitecture after the Cut, an exhibition planned wall by wall for the Benton "
         "Museum of Art at Pomona College. The plan, the rooms and their texts are on its own page.", None),
        ("Papers in art history", None, "Pomona College · Soon",
         "Essays on display, photography and architecture, to be posted here as they are finished.", None),
    ]),
]

# Word for word from the resume.
LEADERSHIP = [
    ("Director of Philanthropy, HMC Board of Trustees – Advancement Committee", "05/25 – Present", [
        "Design, found, and pitch the Harvey Mudd Student Investment Fund and lead fundraising toward its $500K founding goal.",
        "Designed the first student-club fundraising campaigns with Annual Giving and Development, streamlining the process and raising $50K+.",
        "Serve as the student face of HMC’s “Building What Matters” campaign; helped shape its branding, stewardship, and outreach strategy.",
        "Lead events with trustees and friends of the College at the Leader Summit (11/26), the campaign’s kickoff.",
    ]),
    ("Class President, Harvey Mudd College Class of 2028", "05/26 – Present", []),
    ("Student Representative, HMC Board of Trustees – Student Affairs Committee", "09/24 – Present", [
        "Bring student perspectives into college-wide policy decisions.",
    ]),
    ("New International Students and Scholars Mentor", "04/25 – Present", [
        "Mentor 14 international first-years through academic, social, and cultural adjustment via 1:1 guidance and monthly programming.",
    ]),
    ("Mudders Making a Difference | Leadership", "09/24 – Present", [
        "Lead community events with the Office of Civic and Community Engagement (OCCE), including on-campus blood drives, tutor mentoring for the Claremont High School tutoring program, and campaigns for local charities.",
    ]),
]

PHOTOGRAPHY = [
    ("Portfolio for María José", "photography/maria-jose/", "Three photographs · 2026",
     ("maria-jose/three-eyes-in-silver-light.jpg", "Close-up of a face in black and white with three eyes", 1122, 1402)),
]
DECKS = {
    "photography/maria-jose": ("Portfolio for María José", [
        ("maria-jose/eyes-through-a-resting-hand.jpg", "Black-and-white portrait: a young man rests a hand over his face, one eye open between two fingers", 1920, 2400),
        ("maria-jose/rodrigo-as-shot.jpg", "Black-and-white portrait of a young man in glasses and a dark coat, a spray of white orchids across his chest", 1600, 2400),
        ("maria-jose/three-eyes-in-silver-light.jpg", "Close-up of a face in black and white, the eyes and brows repeated so that three eyes look out", 1122, 1402),
    ]),
}


def entry(title, href, facts, words, pic):
    t = f'<a href="{{p}}{href}">{title}</a>' if href else title
    more = f'<p class="more"><a href="{{p}}{href}">More on this project →</a></p>' if href else ""
    picture = ""
    if pic:
        src, alt, w, h = pic
        inner = img(src, alt, w, h)
        picture = f'<a class="e-pic" href="{{p}}{href}" tabindex="-1" aria-hidden="true">{inner}</a>' if href else f'<div class="e-pic">{inner}</div>'
    return (f'<article class="entry"><div class="e-words"><h3>{t}</h3><p class="g">{facts}</p>'
            f'<p>{words}</p>{more}</div>{picture}</article>')


def room(intro, groups, label):
    """A room: the room's words, then a column of headings down the left and entries down the right."""
    rows = "".join(
        f'<div class="row"><h2 class="g">{name}</h2><div class="entries">{"".join(entry(*e) for e in items)}</div></div>'
        for name, items in groups)
    head = f'<div class="row lead"><h2 class="g">{label}</h2><div class="room-words">{intro}</div></div>' if intro else ""
    return f'<section class="wrap room" aria-label="{label}">{head}{rows}</section>'


def leadership_room():
    def bullets_of(bullets):
        lis = "".join("<li>" + html.escape(b, quote=False) + "</li>" for b in bullets)
        return "<ul>" + lis + "</ul>" if bullets else ""
    items = "".join(
        f'<article class="entry cv"><div class="e-words"><h3>{html.escape(role, quote=False)}</h3><p class="g">{dates}</p>'
        f'{bullets_of(bullets)}</div></article>'
        for role, dates, bullets in LEADERSHIP)
    return (f'<section class="wrap room" aria-label="Leadership"><div class="row"><h2 class="g">Leadership experience</h2>'
            f'<div class="entries">{items}</div></div></section>')


# ---------- The frame ----------
def corner(p, title, home=False):
    plus_label = ' aria-label="Plus: a drawing everyone adds a line to"'
    links = "".join(
        f'<a href="{p}{slug}/"{plus_label if slug == "plus" else ""}>{name}</a>'
        for slug, name in ROOMS)
    if home:
        left = '<div class="corner"><h1>Rodrigo Penide Lema</h1></div>'
    else:
        left = (f'<a class="corner home-name" href="{p}">{signature("mark")}'
                f'<span class="who"><span>Rodrigo Penide Lema</span><span>{title}</span></span></a>')
    return f"""{left}
<nav class="corner-r rooms" aria-label="Rooms">{links}<a href="{p}about/">About</a></nav>
<button type="button" class="corner-r menu-btn" data-menu="open" aria-expanded="false">Index</button>"""


def foot():
    return f"""<footer class="foot">
  <span>© {YEAR} Rodrigo Penide Lema</span>
  <span class="g">English for now; español y galego, pronto.</span>
</footer>"""


def frame(path, title, body, room=None, home=False, label=None, cls=""):
    depth = len([s for s in path.split("/") if s])
    p = "/" if path.endswith(".html") else "../" * depth
    overlay = "".join(f'<li><a href="{p}{slug}/">{name}</a></li>' for slug, name in ROOMS)
    desc = "Rodrigo Penide Lema: engineering at Harvey Mudd, art history at Pomona. Things made, and things read."
    classes = " ".join(c for c in ["page", f"page-{room}" if room else "", "page-home" if home else "", cls] if c)
    out_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<link rel="stylesheet" href="{p}assets/css/site.css">
</head>
<body>
<div class="{classes}">
<header>
{corner(p, label or title.split(" · ")[0], home)}
</header>
<main>
{body.replace("{p}", p)}
</main>
{foot()}
</div>
<div class="overlay" hidden>
  <div class="bar"><a href="{p}">Rodrigo Penide Lema</a><button type="button" data-menu="close">Close</button></div>
  <ul>{overlay}<li><a href="{p}about/">About</a></li></ul>
</div>
<script src="{p}assets/js/site.js"></script>
</body>
</html>
"""
    if room and not home:
        out_html = out_html.replace(f'<a href="{p}{room}/"', f'<a href="{p}{room}/" aria-current="page"', 1)
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    if path.endswith(".html"):
        out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(out_html)


# ---------- Building blocks ----------
def label(title, lines, intro=""):
    """The top of a project: its title, a few plain facts in grey, then the text."""
    ls = "".join(f"<p>{l}</p>" for l in lines)
    i = f'<div class="intro">{intro}</div>' if intro else ""
    return f'<div class="head"><h1>{title}</h1><div class="facts g">{ls}</div>{i}</div>'


def fig(src, alt, w, h, caption="", lazy=True, cls=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="shot {cls}">{img(src, alt, w, h, lazy)}{cap}</figure>'


def part(text, *figs, first=False):
    """One part of a project: a column of words, then its pictures, large, underneath."""
    n = len(figs)
    pics = f'<div class="pics n{n}">{"".join(figs)}</div>' if figs else ""
    return (f'<section class="wrap part{" first" if first else ""}">'
            f'<div class="words">{text}</div>{pics}</section>')


def back(slug):
    return f'<section class="wrap part"><p class="back"><a href="{{p}}{slug}/">← {ROOM_NAME[slug]}</a></p></section>'


def h(t):
    return f'<h2>{t}</h2>'


G = '<span class="g">{}</span>'.format

PAGES = []


def project(path, title, room_slug, label_text, body):
    PAGES.append(dict(path=path, title=f"{title} · Rodrigo Penide Lema", room=room_slug, label=label_text,
                      body=body + back(room_slug)))


# ---------- Home: the signature, and nothing else ----------
HOME = f'<section class="hero" aria-label="Signature"><div class="logo-box">{signature("sig")}</div></section>'
PAGES.append(dict(path="", title="Rodrigo Penide Lema", home=True, body=HOME, cls="still"))

# ---------- The rooms ----------
PAGES.append(dict(path="experience", title="Experience · Rodrigo Penide Lema", room="experience",
                  body=room(EXPERIENCE_INTRO, EXPERIENCE, "Experience")))
PAGES.append(dict(path="reading", title="Reading · Rodrigo Penide Lema", room="reading",
                  body=room(READING_INTRO, READING, "Reading")))
PAGES.append(dict(path="leadership", title="Leadership · Rodrigo Penide Lema", room="leadership",
                  body=leadership_room()))
PAGES.append(dict(path="photography", title="Photography · Rodrigo Penide Lema", room="photography",
                  body=room("<p>Photographs, gathered into projects. Each one is a sequence to scroll through, from one edge of the screen to the other.</p>",
                            [("Projects", [(t, href, facts, "", pic) for t, href, facts, pic in PHOTOGRAPHY])], "Photography")
                  .replace("<p></p>", "")))

# ---------- Photography: one slide deck per project ----------
for path, (title, slides) in DECKS.items():
    track = "".join(f'<figure class="slide">{img(src, alt, w, hh, lazy=k > 1)}</figure>'
                    for k, (src, alt, w, hh) in enumerate(slides))
    PAGES.append(dict(path=path, title=f"{title} · Rodrigo Penide Lema", room="photography", label="Photography", cls="deck-page", body=
        f'<section class="deck" aria-label="{title}"><h1 class="deck-title">{title}</h1>'
        f'<div class="track" tabindex="0" aria-label="{len(slides)} photographs; scroll to move through them">{track}</div></section>'))

# ---------- NorthStar ----------
project("experience/northstar", "NorthStar", "experience", "NorthStar",
    part(label("Sensing an electron beam", ["NorthStar Radioisotopes, Ltd.", "Sponsored project, 09/26 – Present", G("Modelled in FLUKA before it is built")],
               """<p>An electron beam has a shape, and inside NorthStar's radioisotope accelerator nobody can stand beside it to look. Since September 2026, on a sponsored project with NorthStar Radioisotopes, I have been designing, fabricating and integrating the system that will look for them: an autonomous sensor that sits where the beam runs and reports its shape back to the people who operate the machine.</p>
    <p>Everything in that system has to survive the place it is going. The accelerator holds a high vacuum, so each of the more than thirty parts I have drawn in CAD is designed to be at home in one. Before any of them is made, we model the nuclear properties of its material in FLUKA, the particle-transport code written at CERN, so that a part that was going to fail has already failed, quietly, on a screen.</p>
    <p>The rest of the work is writing it down: why each choice was made, how it was tested and validated, and how it joins the system NorthStar already runs. The project is under way, and this page will grow as more of it can be shared.</p>"""),
         fig("northstar.jpg", "A particle accelerator on its delivery day: a large ring of dark magnets wrapped in blue and red tubing, pressure gauges in front, a worker bending down beside it", 2000, 1333, "The accelerator our system is designed for, on the day it arrived. Photograph: NorthStar.", lazy=False), first=True))

# ---------- Kreios ----------
project("experience/kreios", "Kreios Space", "experience", "Kreios Space",
    part(label("Test hardware for plasma thrusters", ["Kreios Space, 05/26 – 07/26", "Assembly, Integration, and Test Engineering Intern", G("Under a NATO confidentiality agreement")],
               """<p>A plasma thruster is tested in a room that stands in for space, and at Kreios Space, in the summer of 2026, my job was to build what that room was missing. I designed, machined and fitted hardware into the company's vacuum-chamber test facilities: a panel that controls the flow rate of three noble gases into the chamber, better racks for the tests, and three custom supports that hold proprietary sensing systems in place inside it.</p>
    <p>Between builds I ran impedance tests and plasma diagnostics across several thruster configurations, and kept running into the same gap. The lab's existing tests had never been written down; what a test was, and how it had gone, lived with whoever had run it. I built the lab's first documentation workflows, so that a test done once can now be read, and repeated, by someone who was not in the room.</p>
    <p>Much of this work is confidential, so the page stays mostly in words, and the test hall below is as much of it as I can show.</p>"""),
         fig("kreios.jpg", "The Kreios Space test hall seen from above: two steel vacuum chambers, workbenches and the company name on a concrete wall", 1800, 1350, "The test hall, seen from above.", lazy=False), first=True))

# ---------- E80 ----------
project("experience/e80", "A robot that floated", "experience", "The E80 robot",
    part(label("A robot that floated", ["Engineering 80, Harvey Mudd, spring 2026", "Baby Beach, Dana Point", G("With Emily Bersin, Anna Chen and TJ Kidd")],
               "<p>We built a surface robot to measure the sea at five points of a beach in Dana Point: six motors, and three sensors about 15 cm down. Two of the three sensors got the water wrong.</p>"),
         fig("e80-render.png", "A drawing of the robot: a square PVC frame with an orange float, a blue electronics box on top and motors at the corners", 614, 407, "The robot, as drawn before it was built.", lazy=False, cls="sheet-pic"), first=True)
    + part(h("The robot") + """
    <p>The frame was a floating box of PVC pipe, with an upper platform and a lower mesh, so the sensing structure stayed under water while the robot stayed afloat. The waterproof electronics box sat in the middle of the top platform, to spread the weight evenly and keep the cables short.</p>
    <p>The turbidity sensor pointed down through the platform inside a length of PVC pipe, with its opening facing the direction of travel so fresh water kept flowing past it.</p>""",
           fig("e80-frame.png", "A drawing of the PVC frame from above, with its floats cut to fit", 587, 425, "The frame and its floats.", cls="sheet-pic"),
           fig("e80-sketch.png", "A hand sketch of the robot from the side", 740, 330, "An early sketch.", cls="sheet-pic"))
    + part(h("The circuits") + """
    <p>Each sensor needed its own amplifier to turn a tiny signal into something the Teensy could read: an inverting offset amplifier with a buffer for the thermistor, a non-inverting pair for the pH probe, and for turbidity a 555 timer pulsing an infrared diode, read by a photodiode through a transimpedance amplifier.</p>""",
           fig("e80-thermistor.jpg", "Circuit diagram of the thermistor amplifier", 1260, 680, "Temperature: the thermistor circuit."),
           fig("e80-turbidity-circuit.jpg", "Circuit diagram of the turbidity photodiode amplifier", 1280, 610, "Turbidity: the photodiode circuit."))
    + part(h("What the sea said") + """
    <p>The robot did everything we asked of it. It floated, followed its path, stopped at each location and logged every sample.</p>
    <p>The thermistor agreed with the sea: an average of 17.86 °C, less than half a degree from the 18.2 °C we measured by hand. The other two did not. The pH sensor read three to four points low, and the turbidity sensor read between 0.28 and 0.54 NTU, where a classmate's sample of the same water measured 13.3.</p>""",
           fig("e80-temperature.jpg", "Graph of temperature at five locations, flat near 17.9 degrees", 1372, 818, "Temperature at the five locations."),
           fig("e80-ph.jpg", "Graph of pH at five locations, far below the expected line", 1377, 818, "pH, against the expected value."),
           fig("e80-turbidity.jpg", "Graph of turbidity at five locations, all below 0.6", 1389, 818, "Turbidity at the five locations."))
    + part(h("What I learned") + """
    <p>The sensors were not broken. They had been calibrated in fresh water, and the sea is not fresh water: salt changes how a thermistor and a pH probe behave, and our turbidity amplifier had so much gain that it saw almost nothing at all.</p>
    <p>The robot worked. The lesson was about calibration: test the whole sensor, mounted, in the water it will actually meet.</p>
    <p class="g">Thanks to Professors Helms, Mohanty, Sinopoli and Yang, to Lynn and Xavier, and to Angie Zhou and Spencer Michaelson for sharing their measurements of the water.</p>"""))

# ---------- The winch ----------
project("experience/winch", "A winch for a mine shaft", "experience", "A winch for a mine shaft",
    part(label("A winch for a mine shaft", ["Mine Shaft Sensor Deployment System", "Engineering project with an HMC alumnus, 01/25 – 06/25", G("A $400 budget")],
               """<p>Six hundred feet is a long way to lower anything on four hundred dollars. Between January and June of 2025, with a Harvey Mudd alumnus, I designed and fabricated a collapsible, motorized winch that lowers a sensor payload more than six hundred feet down a mine shaft, carrying gas sensors and a live video feed down so that nobody has to climb down to see what is there.</p>
    <p>The budget made most of the decisions. Collapsible meant the winch could be carried to the mouth of the shaft and folded away again afterwards; motorized meant the payload came back up without anyone hauling on a line; and four hundred dollars meant every part had to earn its place on a machine that still had to wind in six hundred feet of cable.</p>"""), first=True))

# ---------- MuddSub ----------
project("experience/muddsub", "Two underwater vehicles", "experience", "MuddSub",
    part(label("Two underwater vehicles", ["MuddSub", "Two Autonomous Underwater Vehicles, 01/24 – Present"],
               """<p>Since January 2024 I have worked with MuddSub on two autonomous underwater vehicles, and the part of it I keep coming back to happens in the ocean. We deploy the vehicles there on Arduino-based control, with their sensors built in, and what they bring back up is data: readings I then analyse and present in MATLAB, so that a dive becomes something the rest of the team can look at and argue over on dry land.</p>"""), first=True))

# ---------- Rocketry ----------
project("experience/rocketry", "Rockets, flown first on a screen", "experience", "Mudd Advanced Rocketry",
    part(label("Rockets, flown first on a screen", ["Mudd Advanced Rocketry Club", "Structures and Simulations Team Member, 09/24 – Present", G("L1 high-power rocketry certification")],
               """<p>A rocket has already flown, many times, before it leaves the ground. On the structures and simulations team of the Mudd Advanced Rocketry Club, which I joined in September 2024, I lead the simulations that do that flying ahead of each launch: the flight dynamics in OpenRocket, and in MATLAB the stresses the airframe has to carry on the way up.</p>
    <p>In June 2025 we took a rocket to FAR-Unlimited, in the Mojave Desert, and competed; I came home with my Level 1 certification in high-power rocketry.</p>"""), first=True))

# ---------- People and animals ----------
project("experience/human-animal", "People and animals", "experience", "People and animals",
    part(label("People and animals", ["“Designing for the Human Animal Experience”", "Sponsored project with The Salvation Army, 02/25 – Present", G("With the CARI Center")],
               """<p>The Salvation Army is building a new Center of Hope in Anaheim, and part of it will be given over to animals. Since February 2025, on a sponsored project called “Designing for the Human Animal Experience,” I have been working with the CARI Center to design the animal-therapy community spaces of the new Center, for people recovering from homelessness and addiction in Orange County.</p>
    <p>The question under the design is how time spent with an animal might help someone rebuild trust and a sense of purpose. Human-centred design answers it from the side of the people who will use the place, so the spaces are being worked out from them outwards, before anyone settles what the rooms should look like.</p>"""), first=True))

# ---------- Bioregional ----------
project("reading/bioregional", "The materials of a region", "reading", "The materials of a region",
    part(label("The materials of a region", ["LA Bureau of Resources (LABoR), 08/26 – Present", "Founding Research Fellow, under Prof. Jia Yi Gu", G("After a residency at Atelier LUMA, Arles, summer 2026")],
               """<p>Every building is made of somewhere, and in Los Angeles hardly anyone can say where. I spent the summer of 2026 in a residency on bioregional materials at Atelier LUMA in Arles, walking quarries of limestone and sand in a hard hat, picking up clay off cracked ground, watching blocks of stone fed to a circular saw, and learning to follow a material back from the building to the people who dig, cut and shape it, and the distances it travels in between.</p>
    <p>Back in California I helped establish the LA Bureau of Resources, LABoR, a bioregional materials initiative for Southern California, with Professor Jia Yi Gu, faculty from Harvey Mudd, MIT, USC and SCI-Arc, and researchers at Atelier LUMA. I am its founding research fellow and its only student researcher.</p>
    <p>With Professor Gu I co-designed a method for mapping the bioregional material supply chain of Los Angeles, its streams of material, its suppliers and its craftspeople, adapted from the research at LUMA. The map is there to find where building in the region could source and fabricate close to home, and where an alternative kind of construction might already have its materials lying within reach.</p>"""),
         fig("quarry-walk.jpg", "The residency group in hard hats and orange vests walking across a sand quarry", 1320, 977, "Walking a quarry with the residency, summer 2026.", lazy=False),
         fig("clay.jpg", "A hand holding a lump of pale clay over cracked dry ground", 1320, 1752, "Clay, picked up on site.", cls="narrow"),
         fig("stone-saw.jpg", "A man feeds a block of limestone to a large circular saw", 1320, 738, "Cutting limestone into blocks."), first=True))

# ---------- The archive ----------
project("reading/archive", "An archive of voices", "reading", "An archive of voices",
    part(label("An archive of voices", ["Comparative Literature Research, 02/25 – Present", "Under Humanities Chair Prof. Isabel Balseiro", G("3,000+ documents, 120+ hours of interviews")],
               """<p>An archive is only as good as the way into it. Since February 2025 I have worked with Professor Isabel Balseiro, chair of the Humanities department at Harvey Mudd, building and keeping a digital archive of more than 3,000 documents and over 120 hours of recorded interviews, organised with Python and Zotero so that a voice recorded years ago can be found by someone who does not yet know it is there.</p>
    <p>The archive sits inside a longer apprenticeship in how scholarship gets made. I have edited and proofread three books, along with articles and book reviews; I help track the department's finances and grants; and I have served as the student representative on two faculty search committees.</p>"""), first=True))

# ---------- Journal ----------
PAGES.append(dict(path="journal", title="Journal · Rodrigo Penide Lema", room="journal", body=
    '<section class="wrap room"><div class="row lead"><h2 class="g">Journal</h2><div class="room-words"><p>Notes, newest first. The first entry is on its way.</p></div></div></section>'))

# ---------- + ----------
PLUS = """<section class="wrap plus-page" aria-label="Plus: a drawing everyone adds one line to">
  <div class="sheet">
    <canvas tabindex="0" aria-label="A shared drawing. Drag to add your line, or press Enter." aria-describedby="plus-how"></canvas>
  </div>
  <div class="about-sheet">
    <p>A drawing everyone adds one line to, started in 2026.</p>
    <p class="g" id="plus-how">One line each, in one stroke. For now your line stays on your screen; soon every line will join the same drawing.</p>
    <output aria-live="polite" data-plus-status>The line on the paper is mine. Add one of yours.</output>
  </div>
</section>"""
PAGES.append(dict(path="plus", title="+ · Rodrigo Penide Lema", room="plus", label="Untitled (Lines)", body=PLUS))

# ---------- About ----------
PAGES.append(dict(path="about", title="About · Rodrigo Penide Lema", room="about", label="About", body=
    part(label("Rodrigo Penide Lema", ["B.S. Engineering, Harvey Mudd College", "B.A. Art History, Pomona College", "Expected May 2028"],
               """<p>I study how things are made, and why they matter.</p>
    <p>Most of my work happens where those two questions meet: in a vacuum chamber, in an archive of interviews, in a map of the materials that grow and are made around Los Angeles. I am working towards a degree in engineering at Harvey Mudd and another in art history at Pomona, and each keeps lending the other its questions.</p>
    <p><span class="g">Languages</span><br>Spanish, Galician and Portuguese, natively. English, fluently, and French, conversationally.</p>
    <p><span class="g">Honours</span><br>Randall Lewis Fellow in Innovation and Entrepreneurship. Emerging Leader Award, Harvey Mudd, 2025 and 2026. High school valedictorian.</p>"""),
         fig("portrait.jpg", "Rodrigo in a navy pinstripe shirt under an oak tree on campus", 1200, 1500, lazy=False, cls="narrow"), first=True)))

# ---------- 404 ----------
PAGES.append(dict(path="404.html", title="Not found · Rodrigo Penide Lema", label="Not found", body=
    '<section class="wrap room"><div class="row lead"><h2 class="g">Not found</h2><div class="room-words"><p>This page is not here. <a href="{p}">Back to the beginning</a>.</p></div></div></section>'))


def moved(old, new):
    """A page that has changed address: send the visitor on, at once."""
    out = ROOT / old / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved · Rodrigo Penide Lema</title>
<meta http-equiv="refresh" content="0; url=/{new}/">
<link rel="canonical" href="https://penidelema.com/{new}/">
<meta name="robots" content="noindex">
<style>body{{margin:24px;background:#fff;color:#000;font:13px/1.4 Arial,"Helvetica Neue",Helvetica,sans-serif}}</style>
</head>
<body><p>This page is now at <a href="/{new}/">{new}</a>.</p></body>
</html>
""")


if __name__ == "__main__":
    for page in PAGES:
        frame(page["path"], page["title"], page["body"], page.get("room"), home=page.get("home", False),
              label=page.get("label"), cls=page.get("cls", ""))
    for old, new in MOVED.items():
        moved(old, new)
    print(f"Built {len(PAGES)} pages and {len(MOVED)} redirects")
