"""Draws "Never Touched It" as SVG: an innocent cat, a tipped mug, and the evidence.

Usage: python3 art.py > cat_mug.svg
"""

import math
import random

SIZE = 1024
CAT_SHIFT = -36
LIFT = 24
INK = "#5a2a12"
FUR = "#ee9a3f"
FUR_DARK = "#c96a1f"
FUR_LIGHT = "#ffc06a"
CREAM = "#fff1d8"
COFFEE = "#4a2410"
COFFEE_LIGHT = "#8a4a22"

# Outline shapes reused both as fills and as clip paths for fur texture.
HEAD = (
    "M188 330 C192 228 268 188 370 188 C472 188 548 228 552 330 "
    "C566 372 590 392 602 402 C574 408 566 414 556 418 C572 434 578 446 582 456 "
    "C548 452 540 456 528 460 C490 506 436 522 370 522 C304 522 250 506 212 460 "
    "C200 456 192 452 158 456 C162 446 168 434 184 418 C174 414 166 408 138 402 "
    "C150 392 174 372 188 330 Z"
)
BODY = (
    "M262 470 C232 540 188 612 180 700 C168 790 200 848 268 858 "
    "L476 858 C544 848 574 790 562 700 C552 612 508 540 478 470 Z"
)
TAIL = (
    "M222 800 C140 822 92 790 90 730 C88 690 110 658 140 660 C170 662 176 696 160 716 "
    "C150 732 160 760 196 760 C232 760 262 756 290 790 C300 826 262 846 222 800 Z"
)


def defs():
    return f"""<defs>
  <linearGradient id="wall" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#4f9c9c"/><stop offset="0.55" stop-color="#2f717a"/>
    <stop offset="1" stop-color="#1b4752"/>
  </linearGradient>
  <linearGradient id="table" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#d9b887"/><stop offset="0.5" stop-color="#f3dcb2"/>
    <stop offset="1" stop-color="#f8e6c2"/>
  </linearGradient>
  <radialGradient id="head" cx="0.42" cy="0.32" r="0.75">
    <stop offset="0" stop-color="{FUR_LIGHT}"/><stop offset="0.55" stop-color="{FUR}"/>
    <stop offset="1" stop-color="#d97826"/>
  </radialGradient>
  <linearGradient id="body" x1="0" y1="0" x2="1" y2="0.4">
    <stop offset="0" stop-color="{FUR_LIGHT}"/><stop offset="0.45" stop-color="{FUR}"/>
    <stop offset="1" stop-color="{FUR_DARK}"/>
  </linearGradient>
  <linearGradient id="mug" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ff7a62"/><stop offset="0.35" stop-color="#e8463a"/>
    <stop offset="1" stop-color="#8f1d24"/>
  </linearGradient>
  <radialGradient id="spill" cx="0.45" cy="0.4" r="0.7">
    <stop offset="0" stop-color="#6a3315"/><stop offset="0.7" stop-color="{COFFEE}"/>
    <stop offset="1" stop-color="#321608"/>
  </radialGradient>
  <radialGradient id="iris" cx="0.5" cy="0.7" r="0.7">
    <stop offset="0" stop-color="#d9f26b"/><stop offset="0.6" stop-color="#86b52e"/>
    <stop offset="1" stop-color="#3f6416"/>
  </radialGradient>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="14"/>
  </filter>
  <filter id="haze" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="5"/>
  </filter>
  <radialGradient id="vignette" cx="0.5" cy="0.46" r="0.72">
    <stop offset="0.62" stop-color="#0c2028" stop-opacity="0"/><stop offset="1" stop-color="#0c2028" stop-opacity="0.45"/>
  </radialGradient>
  <linearGradient id="daylight" x1="1" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff3bd"/><stop offset="1" stop-color="#ffd58a"/>
  </linearGradient>
  <linearGradient id="fadein" x1="0" y1="640" x2="0" y2="730" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/>
  </linearGradient>
  <mask id="legfade" maskUnits="userSpaceOnUse" x="0" y="0" width="{SIZE}" height="{SIZE}">
    <rect width="{SIZE}" height="{SIZE}" fill="url(#fadein)"/>
  </mask>
  <clipPath id="wallclip"><rect width="{SIZE}" height="650"/></clipPath>
  <clipPath id="headclip"><path d="{HEAD}"/></clipPath>
  <clipPath id="bodyclip"><path d="{BODY}"/></clipPath>
  <clipPath id="tailclip"><path d="{TAIL}"/></clipPath>
</defs>"""


def background(rng):
    parts = [f'<rect width="{SIZE}" height="{SIZE}" fill="url(#wall)"/>']
    # Morning light through a window, falling across the wall from the upper left.
    for x, y in ((590, 40), (790, 40), (560, 292), (760, 292)):
        parts.append(
            f'<path d="M{x} {y} h180 l-26 226 h-180 Z" fill="url(#daylight)" opacity="0.3" filter="url(#haze)"/>'
        )
    # The cat's own shadow on the wall, thrown away from the window.
    parts.append(
        f'<g clip-path="url(#wallclip)"><g transform="translate({CAT_SHIFT - 58} 14)" fill="#0d2a32" opacity="0.26" filter="url(#soft)">'
        f'<path d="{HEAD}"/><path d="{BODY}"/></g></g>'
    )
    parts.append('<rect y="652" width="1024" height="316" fill="url(#table)"/>')
    parts.append('<rect y="650" width="1024" height="6" fill="#fff4da" opacity="0.8"/>')
    for _ in range(46):
        x = rng.uniform(-80, 980)
        y = rng.uniform(672, 955)
        length = rng.uniform(80, 260)
        parts.append(
            f'<path d="M{x:.0f} {y:.0f} q{length / 2:.0f} {rng.uniform(-6, 6):.0f} {length:.0f} 0" '
            f'fill="none" stroke="#b98a55" stroke-width="{rng.uniform(1.2, 2.6):.1f}" opacity="0.35"/>'
        )
    parts.append('<rect y="962" width="1024" height="34" fill="#b9854f"/>')
    parts.append('<rect y="962" width="1024" height="6" fill="#ffe9bf"/>')
    parts.append(f'<rect y="996" width="1024" height="{28 + LIFT}" fill="#173a43"/>')
    return "".join(parts)


def fur(rng, clip, box, count, centre):
    """Short strokes that radiate from `centre`, clipped to one body part."""
    x0, y0, x1, y1 = box
    strokes = []
    for _ in range(count):
        x = rng.uniform(x0, x1)
        y = rng.uniform(y0, y1)
        angle = math.atan2(y - centre[1], x - centre[0]) + rng.uniform(-0.25, 0.25)
        length = rng.uniform(9, 20)
        colour = rng.choice((FUR_LIGHT, FUR_DARK, "#ffd493", "#b85f1c"))
        strokes.append(
            f'<path d="M{x:.1f} {y:.1f} l{math.cos(angle) * length:.1f} {math.sin(angle) * length:.1f}" '
            f'stroke="{colour}" stroke-width="{rng.uniform(1.0, 2.2):.1f}" stroke-linecap="round" opacity="0.6"/>'
        )
    return f'<g clip-path="url(#{clip})">{"".join(strokes)}</g>'


def outlined(path, fill, width=5):
    return f'<path d="{path}" fill="{fill}" stroke="{INK}" stroke-width="{width}" stroke-linejoin="round"/>'


def stripe(path, width):
    return f'<path d="{path}" fill="none" stroke="#b4571a" stroke-width="{width}" stroke-linecap="round"/>'


def rim_light(shape, clip):
    """A warm edge along the window side, so the cat lifts off the teal wall."""
    return (
        f'<g clip-path="url(#{clip})"><path d="{shape}" transform="translate(-11 5)" fill="none" '
        'stroke="#fff0b8" stroke-width="16" opacity="0.75" filter="url(#haze)"/></g>'
    )


def cat_body(rng):
    parts = [
        '<ellipse cx="380" cy="858" rx="260" ry="30" fill="#5b3616" opacity="0.38" filter="url(#soft)"/>',
        outlined(BODY, "url(#body)"),
        fur(rng, "bodyclip", (170, 470, 575, 860), 520, (370, 480)),
        '<g clip-path="url(#bodyclip)">',
        stripe("M170 650 q50 -6 82 26", 20),
        stripe("M160 718 q48 -8 80 20", 20),
        stripe("M580 640 q-52 -4 -84 28", 20),
        stripe("M590 710 q-50 -6 -84 22", 20),
        "</g>",
        # Chest bib.
        f'<path d="M286 500 C300 590 318 650 344 676 L356 660 L370 700 L386 662 L398 678 '
        f'C428 650 444 590 456 500 C410 530 330 530 286 500 Z" fill="{CREAM}"/>',
        rim_light(BODY, "bodyclip"),
        outlined(TAIL, "url(#body)"),
        fur(rng, "tailclip", (88, 655, 300, 846), 170, (230, 740)),
        '<g clip-path="url(#tailclip)">',
        stripe("M92 700 q36 14 72 6", 17),
        stripe("M92 752 q40 0 70 -26", 17),
        stripe("M150 824 q10 -30 34 -62", 17),
        "</g>",
    ]
    return "".join(parts)


def front_legs():
    """Two primly-together legs. The right paw is the one that did it."""
    left = "M296 640 C286 730 280 796 280 826 C262 842 260 872 292 876 L352 876 C372 870 368 840 364 826 C366 772 368 706 366 650"
    right = "M380 650 C380 706 382 772 384 826 C378 842 376 870 398 876 L458 876 C490 872 486 842 468 826 C468 796 462 730 450 640"
    # The tops of the legs melt into the chest instead of ending in a hard edge.
    parts = [f'<g mask="url(#legfade)">{outlined(left, "url(#body)")}{outlined(right, "url(#body)")}</g>']
    parts.append(
        f'<path d="M280 826 C262 842 260 872 292 876 L352 876 C372 870 368 840 364 826 '
        f'C338 812 308 812 280 826 Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
    )
    # Coffee-soaked paw: a wet, uneven tide mark with splashes further up the leg.
    parts.append(
        f'<path d="M384 816 C392 800 399 824 408 820 C418 814 416 780 428 786 C438 792 430 814 444 818 '
        f'C454 820 460 802 468 812 C474 822 468 826 468 826 C486 842 490 872 458 876 '
        f'L398 876 C376 870 378 842 384 816 Z" fill="{COFFEE_LIGHT}"/>'
        f'<path d="M384 826 C378 842 376 870 398 876 L458 876 C490 872 486 842 468 826" fill="none" '
        f'stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        f'<g fill="{COFFEE_LIGHT}"><circle cx="404" cy="786" r="6"/><circle cx="447" cy="784" r="4"/>'
        '<circle cx="420" cy="758" r="3.5"/></g>'
    )
    parts.append(f'<path d="M398 846 C420 836 452 838 468 850 C470 870 462 872 456 872 L400 872 Z" fill="{COFFEE}"/>')
    for x in (303, 327, 421, 445):
        parts.append(f'<path d="M{x} 874 q-2 -14 1 -22" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(parts)


def ears():
    parts = []
    for outer, inner in (
        ("M196 300 C184 220 190 140 214 108 C256 122 306 168 326 204 Z",
         "M214 268 C208 222 208 172 222 142 C250 158 280 186 296 208 Z"),
        ("M544 300 C556 220 550 140 526 108 C484 122 434 168 414 204 Z",
         "M526 268 C532 222 532 172 518 142 C490 158 460 186 444 208 Z"),
    ):
        parts.append(outlined(outer, FUR))
        parts.append(f'<path d="{inner}" fill="#f7a59a"/>')
    return "".join(parts)


def eye(cx, cy, gaze):
    """A round, glossy eye. `gaze` offsets the iris from the centre of the white."""
    gx, gy = gaze
    ix, iy = cx + gx, cy + gy
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="55" ry="59" fill="#fffdf4" stroke="{INK}" stroke-width="6"/>'
        f'<circle cx="{ix}" cy="{iy}" r="38" fill="url(#iris)" stroke="#2c430d" stroke-width="3"/>'
        f'<ellipse cx="{ix}" cy="{iy}" rx="23" ry="28" fill="#17100a"/>'
        f'<circle cx="{ix - 12}" cy="{iy - 14}" r="11" fill="#fff"/>'
        f'<circle cx="{ix + 13}" cy="{iy + 13}" r="5" fill="#fff"/>'
        # A shallow upper lid: wide-eyed, but not startled.
        f'<path d="M{cx - 40} {cy - 43} C{cx - 24} {cy - 64} {cx + 24} {cy - 64} {cx + 40} {cy - 43} '
        f'Q{cx} {cy - 54} {cx - 40} {cy - 43} Z" fill="#5a2a12" opacity="0.22"/>'
    )


def music_note(x, y, scale, tilt):
    return (
        f'<g transform="translate({x} {y}) rotate({tilt}) scale({scale})" fill="#fff6da" stroke="#173a43" stroke-width="4">'
        '<path d="M14 0 V-62 C24 -48 44 -46 42 -24 C36 -38 26 -40 22 -40 V0 Z"/>'
        '<ellipse cx="2" cy="2" rx="18" ry="13" transform="rotate(-20 2 2)"/></g>'
    )


def face():
    # Up and away from the mug, which is down and to the right.
    gaze = (-19, -11)
    parts = [eye(296, 348, gaze), eye(444, 348, gaze)]
    # Level, lifted arches. A raised inner end would read as worry, not innocence.
    for d in ("M254 252 Q290 232 326 252", "M486 252 Q450 232 414 252"):
        parts.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    # Muzzle and nose.
    parts.append(f'<ellipse cx="340" cy="450" rx="48" ry="36" fill="{CREAM}"/>')
    parts.append(f'<ellipse cx="400" cy="450" rx="48" ry="36" fill="{CREAM}"/>')
    parts.append(f'<path d="M350 414 Q370 406 390 414 Q386 430 370 438 Q354 430 350 414 Z" fill="#e86f6c" stroke="{INK}" stroke-width="4"/>')
    # Lips pursed in a nonchalant whistle.
    parts.append(
        f'<ellipse cx="350" cy="466" rx="11" ry="13" transform="rotate(34 350 466)" '
        f'fill="#6b1f1a" stroke="{INK}" stroke-width="6"/>'
    )
    for x0, y0, x1, y1 in (
        (306, 442, 150, 424), (304, 456, 144, 462), (310, 470, 166, 500),
        (434, 442, 592, 424), (436, 456, 598, 462), (430, 470, 574, 500),
    ):
        parts.append(
            f'<path d="M{x0} {y0} Q{(x0 + x1) / 2:.0f} {(y0 + y1) / 2 - 12:.0f} {x1} {y1}" '
            'fill="none" stroke="#fffaf0" stroke-width="3.5" stroke-linecap="round"/>'
        )
    return "".join(parts)


def cat_head(rng):
    parts = [
        '<ellipse cx="370" cy="525" rx="140" ry="22" fill="#8a3f10" opacity="0.4" filter="url(#haze)"/>',
        ears(),
        outlined(HEAD, "url(#head)"),
        fur(rng, "headclip", (140, 188, 600, 522), 560, (370, 370)),
        stripe("M370 196 V252", 17),
        stripe("M330 202 Q336 226 338 246", 13),
        stripe("M410 202 Q404 226 402 246", 13),
        stripe("M190 366 Q212 368 228 378", 11),
        stripe("M550 366 Q528 368 512 378", 11),
        rim_light(HEAD, "headclip"),
        '<g fill="#ff7f6a" opacity="0.34" filter="url(#haze)"><ellipse cx="236" cy="428" rx="30" ry="17"/>'
        '<ellipse cx="504" cy="428" rx="30" ry="17"/></g>',
        face(),
    ]
    return "".join(parts)


def mug():
    """A mug on its side, mouth toward the cat, still rocking."""
    parts = [
        '<ellipse cx="822" cy="842" rx="160" ry="24" fill="#5b3616" opacity="0.4" filter="url(#haze)"/>',
        # Handle, sticking up in the air.
        '<path d="M764 668 C756 578 884 578 878 670" fill="none" stroke="#5c1016" stroke-width="44" stroke-linecap="round"/>',
        '<path d="M764 668 C756 578 884 578 878 670" fill="none" stroke="#e8463a" stroke-width="30" stroke-linecap="round"/>',
        '<path d="M694 648 L916 660 C962 668 964 828 916 836 L694 838 C650 834 650 652 694 648 Z" '
        'fill="url(#mug)" stroke="#5c1016" stroke-width="6" stroke-linejoin="round"/>',
        '<path d="M712 668 L912 678" stroke="#ffd2c4" stroke-width="10" stroke-linecap="round" opacity="0.75"/>',
        '<ellipse cx="694" cy="743" rx="42" ry="95" fill="#fff1e2" stroke="#5c1016" stroke-width="6"/>',
        '<ellipse cx="696" cy="744" rx="28" ry="78" fill="#2a1206"/>',
        f'<path d="M674 778 C684 830 710 826 720 782 C712 796 690 798 674 778 Z" fill="{COFFEE_LIGHT}"/>',
        '<g transform="translate(822 752) rotate(3)" font-family="DejaVu Sans" font-weight="bold" text-anchor="middle" fill="#fff8ec">'
        '<text y="-30" font-size="40">I</text>'
        '<path d="M0 24 C-42 -2 -40 -28 -20 -28 C-8 -28 -2 -20 0 -14 C2 -20 8 -28 20 -28 C40 -28 42 -2 0 24 Z"/>'
        '<text y="62" font-size="32">MY CAT</text></g>',
    ]
    # Rocking arcs: the crime is seconds old.
    for d in ("M942 660 Q982 690 986 740", "M966 632 Q1010 670 1014 726", "M722 596 Q736 576 756 566"):
        parts.append(f'<path d="{d}" fill="none" stroke="#fff6da" stroke-width="9" stroke-linecap="round"/>')
    return "".join(parts)


def spill():
    puddle = (
        "M672 806 C700 798 722 822 764 834 C826 850 900 836 924 870 C946 904 884 914 850 920 "
        "C814 928 818 956 770 962 C730 966 736 936 700 928 C656 920 604 940 592 910 "
        "C582 882 636 880 652 858 C662 842 652 814 672 806 Z"
    )
    parts = [
        outlined(puddle, "url(#spill)", 4).replace(INK, "#2a1206"),
        # The last of it: pooled in the low side of the mouth, then over the lip.
        f'<path d="M671 782 Q694 772 721 784 C718 806 708 822 696 822 C684 822 675 806 671 782 Z" fill="{COFFEE}"/>',
        f'<path d="M680 808 C690 820 702 822 712 810 C712 830 718 842 744 848 C770 856 790 866 782 882 '
        f'C740 894 672 886 636 872 C662 858 684 846 680 808 Z" fill="{COFFEE}"/>',
        '<path d="M695 818 C695 840 686 854 666 866" fill="none" stroke="#c98a55" stroke-width="6" stroke-linecap="round"/>',
        '<path d="M678 786 Q696 780 712 787" fill="none" stroke="#c98a55" stroke-width="4" stroke-linecap="round"/>',
        '<path d="M620 902 C640 892 668 896 690 906" fill="none" stroke="#c98a55" stroke-width="7" stroke-linecap="round"/>',
        '<path d="M806 868 C840 862 870 866 890 878" fill="none" stroke="#e0a56e" stroke-width="8" stroke-linecap="round"/>',
        # Over the table edge.
        f'<path d="M748 950 C762 960 762 988 764 1000 C766 1016 786 1016 788 1000 C790 982 786 964 806 950 Z" fill="{COFFEE}"/>',
        f'<path d="M776 1012 c10 12 12 12 0 12 c-12 0 -10 0 0 -12 Z" fill="{COFFEE}" stroke="{COFFEE}" stroke-width="5"/>',
    ]
    for x, y, r, tilt in (
        (620, 790, 11, 40), (596, 830, 7, 60), (650, 752, 8, 20),
        (944, 920, 9, -50), (900, 946, 6, -30), (566, 934, 8, 70),
    ):
        parts.append(
            f'<path transform="translate({x} {y}) rotate({tilt})" d="M0 {-r * 2} C{r} {-r} {r} {r} 0 {r} '
            f'C{-r} {r} {-r} {-r} 0 {-r * 2} Z" fill="{COFFEE}" stroke="#fff1d8" stroke-width="2"/>'
        )
    return "".join(parts)


def paw_print(x, y, angle, scale):
    toes = "".join(
        f'<ellipse cx="{cx}" cy="{cy}" rx="7" ry="9" transform="rotate({r} {cx} {cy})"/>'
        for cx, cy, r in ((-21, -9, -35), (-8, -23, -10), (9, -23, 10), (22, -9, 35))
    )
    return (
        f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})" fill="{COFFEE}">'
        f'<path d="M0 -7 C13 -7 23 8 19 17 C14 25 7 17 0 17 C-7 17 -14 25 -19 17 C-23 8 -13 -7 0 -7 Z"/>{toes}</g>'
    )


def paw_trail():
    """Three prints walking out of the puddle and straight to the stained paw."""
    # Toes point the way the cat went; each step leaves a little less coffee behind.
    steps = ((566, 932, -80, 1.12, 1.0), (502, 898, -72, 1.04, 0.9), (440, 927, -62, 0.98, 0.78))
    return "".join(
        f'<g opacity="{strength}">{paw_print(x, y, angle, scale)}</g>'
        for x, y, angle, scale, strength in steps
    )


def splashes():
    """Coffee that landed on the white bib: the alibi has a hole in it."""
    drops = ((398, 566, 10, 13), (424, 596, 6, 8), (386, 606, 4, 5), (418, 548, 3, 4))
    return "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate(-24 {x} {y})" fill="{COFFEE_LIGHT}"/>'
        for x, y, rx, ry in drops
    )


def steam():
    """Still hot, so it happened seconds ago."""
    wisps = (
        ("M636 792 C598 752 668 724 632 678 C606 644 640 622 634 596", 15, 0.8),
        ("M592 828 C560 800 598 778 576 746 C560 722 584 706 580 690", 11, 0.65),
        ("M664 640 C644 616 682 596 664 570", 10, 0.6),
    )
    return "".join(
        f'<path d="{d}" fill="none" stroke="#fffaf0" stroke-width="{width}" stroke-linecap="round" '
        f'opacity="{opacity}" filter="url(#haze)"/>'
        for d, width, opacity in wisps
    )


def artwork(seed=7):
    rng = random.Random(seed)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">',
        defs(),
        # The whole set is lifted so the last drip stays inside the frame.
        f'<g transform="translate(0 {-LIFT})">',
        background(rng),
        # The cat sits far enough from the spill for the paw trail to be counted.
        f'<g transform="translate({CAT_SHIFT} 0)">',
        cat_body(rng),
        front_legs(),
        splashes(),
        cat_head(rng),
        "</g>",
        mug(),
        spill(),
        steam(),
        paw_trail(),
        # The whistled tune.
        music_note(578, 396, 0.95, 12),
        music_note(634, 314, 1.3, -8),
        music_note(590, 222, 0.85, 6),
        "</g>",
        f'<rect width="{SIZE}" height="{SIZE}" fill="url(#vignette)"/>',
        "</svg>",
    ]
    return "".join(parts)


if __name__ == "__main__":
    print(artwork())
