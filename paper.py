"""Typeset the three-page note with embedded fonts and vector equations."""

from math import fsum
from pathlib import Path

from matplotlib import get_data_path, rcParams
from matplotlib.path import Path as MPath
from matplotlib.textpath import TextPath
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import loop

ROOT = Path(__file__).resolve().parent
rcParams["mathtext.fontset"] = "stix"
FONTS = Path(get_data_path()) / "fonts" / "ttf"
for name, stem in [("body", "Sans"), ("bold", "Sans-Bold"), ("title", "Serif-Bold")]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / f"DejaVu{stem}.ttf")))

W, H = 612, 792
L, U = 49, 563
INK, DARK = "#132d45", "#223749"
BLUE, RUST, MUTED = "#175697", "#ad461e", "#4c6376"
RULE = "#bed0dd"
REPO = "https://github.com/ElBumdeminGo/vms-isotope-audit"
doc = canvas.Canvas(str(ROOT / "binding.pdf"), pagesize=(W, H), invariant=1)
doc.setTitle("Can the VMS nuclear slopes describe a single binding energy?")
doc.setAuthor("OpenAI Codex | Independent calculation")
doc.setSubject("Two paths, an exact isobaric sign test and a sharp finite-grid error bound")


def text(x, top, s, size=10, font="body", color=DARK, align="left", url=None):
    width = pdfmetrics.stringWidth(s, font, size)
    x -= width * {"left": 0, "right": 1, "center": 0.5}[align]
    if x < 22 or x+width > W-22:
        raise ValueError(f"Horizontal overflow: {s}")
    doc.setFont(font, size)
    doc.setFillColor(HexColor(color))
    doc.drawString(x, H-top, s)
    if url:
        doc.linkURL(url, (x, H-top-2, x+width, H-top+size), relative=0, thickness=0)


def para(top, s, n, size=10.25, lead=15, x=L, width=U-L, color=DARK):
    lines = simpleSplit(s, "body", size, width)
    if len(lines) > n:
        raise ValueError(f"Block {top} needs {len(lines)} lines, allowed {n}")
    for i, line in enumerate(lines):
        text(x, top+i*lead, line, size, color=color)


def rule(y, x0=L, x1=U):
    doc.setStrokeColor(HexColor(RULE))
    doc.setLineWidth(0.65)
    doc.line(x0, H-y, x1, H-y)


def eq(y, latex, size=15, color=INK):
    # Preserve the glyph outlines of STIX math, including quadratic curves.
    tp = TextPath((0, 0), "$"+latex+"$", size=size)
    b = tp.get_extents()
    if b.width > U-L:
        raise ValueError(f"Equation too wide: {latex}")
    doc.saveState()
    doc.translate((W-b.width)/2-b.x0, H-y-b.height/2-b.y0)
    path = doc.beginPath()
    for v, kind in tp.iter_segments(curves=True, simplify=False):
        if kind == MPath.MOVETO:
            path.moveTo(*v)
            last = v
        elif kind == MPath.LINETO:
            path.lineTo(*v)
            last = v
        elif kind == MPath.CURVE3:
            mid, end = v[:2], v[2:]
            path.curveTo(*((last+2*mid)/3), *((end+2*mid)/3), *end)
            last = end
        elif kind == MPath.CURVE4:
            path.curveTo(*v)
            last = v[-2:]
        elif kind == MPath.CLOSEPOLY:
            path.close()
    doc.setFillColor(HexColor(color))
    doc.drawPath(path, stroke=0, fill=1, fillMode=1)
    doc.restoreState()


def heading(y, s):
    text(L, y, s, 13.25, "bold", INK)


def frame(page, name):
    doc.bookmarkPage(str(page))
    doc.addOutlineEntry(name, str(page))
    text(L, 36, "NUCLEAR PHYSICS     /     RESEARCH NOTE", 8.25, "bold", BLUE)
    text(U, 36, "26 DECEMBER 2026", 8.25, "bold", MUTED, "right")
    rule(47)
    rule(744)
    text(L, 763, "github.com/ElBumdeminGo/vms-isotope-audit", 8.5, "body", BLUE, url=REPO)
    text(U, 763, f"{page}   /   3", 8.5, "bold", MUTED, "right")


def arrow(x, y, a, b, color):
    doc.setStrokeColor(HexColor(color))
    doc.setFillColor(HexColor(color))
    doc.setLineWidth(2)
    doc.line(x, H-y, a, H-b)
    x0, y0 = (x+a)/2, H-(y+b)/2
    dx, dy = (1, 0) if x != a else (0, 1)
    p = doc.beginPath()
    p.moveTo(x0+5*dx, y0+5*dy)
    p.lineTo(x0-4*dx+4*dy, y0-4*dy+4*dx)
    p.lineTo(x0-4*dx-4*dy, y0-4*dy-4*dx)
    p.close()
    doc.drawPath(p, fill=1, stroke=0)


def signed(value):
    return f"{value:+.6f}".replace("-", "−")


def routes(y):
    a, b, c, d = loop.edges(loop.printed)
    left, right, top, bot = 112, 267, y+23, y+114
    arrow(left, bot, right, bot, BLUE)
    arrow(right, bot, right, top, BLUE)
    arrow(left, bot, left, top, RUST)
    arrow(left, top, right, top, RUST)
    for x, yy, label, main in [(left, bot, "Fe-64", True), (left, top, "Co-64", False),
                                (right, bot, "Fe-65", False), (right, top, "Co-65", True)]:
        doc.setFillColor(HexColor(INK if main else "#ffffff"))
        doc.setStrokeColor(HexColor(INK))
        doc.circle(x, H-yy, 4.4, stroke=1, fill=1)
        text(x, yy-11 if yy == top else yy+18, label, 9.5, "bold", INK, "center")
    mid = (left+right)/2
    text(mid, top-7, signed(-c), 9, "body", RUST, "center")
    text(mid, bot+15, signed(a), 9, "body", BLUE, "center")
    text(left-8, y+72, signed(-d), 9, "body", RUST, "right")
    text(right+8, y+72, signed(b), 9, "body", BLUE)
    text(mid, y+65, "Route difference", 9, "body", MUTED, "center")
    text(mid, y+82, f"{abs(fsum((a,b,c,d))):.6f} MeV", 11.5, "bold", INK, "center")
    text(356, y+16, "ENERGY CHANGE  /  MeV", 8.3, "bold", MUTED)
    rule(y+26, 356, U)
    vals = [("A first", a+b, BLUE), ("Z first", -c-d, RUST),
            ("Direct", loop.binding(65,27)-loop.binding(64,26), INK)]
    for i, (label, val, color) in enumerate(vals):
        text(356, y+47+i*25, label, 10.5, "bold", color)
        text(U, y+47+i*25, signed(val), 11.5, "bold", color, "right")
    rule(y+108, 356, U)
    text(356, y+126, "Both corrected routes agree with B.", 9.2, "body", MUTED)


frame(1, "The two-path test")
text(L, 85, "Can the VMS nuclear slopes describe", 22.4, "title", INK)
text(L, 113, "a single binding energy?", 22.4, "title", INK)
para(143, "No. The two derivatives printed in the VMS Particle Mechanics Math Appendix [1] give different "
     "energy changes between the same two nuclei. The routes below disagree for every nonzero fixed "
     "asymmetry coefficient. Correcting both derivatives restores agreement.", 4)
heading(207, "1    From iron-64 to cobalt-65")
para(229, "Start with mass number A = 64 and proton number Z = 26. Increase each by one, in either order. "
     "If the slopes describe one energy, both sums must equal the final energy minus the initial energy.", 3)
routes(272)
para(430, "Figure 1. Arrows show integrals of the printed slopes in MeV along two paths through the smooth model. "
     "Values use the illustrative §6.4 coefficients. Totals are rounded after summation.", 3, 9, 13, color=MUTED)
heading(481, "2    A sign reversal on one step")
para(504, "The appendix proposes using the Z derivative to compare isobars, nuclei with the same A. "
     "On the first step of the orange route, the binding formula increases but the printed slope is "
     "negative along the entire segment. At A = 64 the cube root is 4. Volume and surface cancel.", 4)
eq(573, r"B(64,27)-B(64,26)=\frac{44q}{64}-\frac{53c}{4}=+6.405\ \mathrm{MeV}", 15, BLUE)
eq(615, r"\int_{26}^{27} R(64,Z)\,dZ=-\frac{22q}{64}-\frac{53c}{4}=-17.31375\ \mathrm{MeV}", 15, RUST)
para(654, "Here q = 23 MeV and c = 0.71 MeV. The integral equals the midpoint value exactly because R is "
     "linear in Z plus a constant. These numbers compare formulas within a model. No measurement or "
     "decay rate enters the comparison.", 3)
rule(699)
para(716, "Westberg [2] identified the derivative errors. We examine their finite consequences and find the least "
     "change needed for consistency on a grid. This independent note makes no priority or award claim.", 2, 9, 13, color=MUTED)
doc.showPage()

frame(2, "Circulation and the sharp bound")
text(L, 86, "Why the discrepancy cannot cancel", 21.6, "title", INK)
heading(119, "3    The pair of equations under test")
para(142, "In §11.2.2 A, D, E and H of [1], hold (v, s, q, c) = K times the four budget ratios fixed. Set the "
     "microscopic correction to its default zero. Write x = (A − 2Z)/A, since N = A − Z. The binding "
     "energy and the two printed slopes are", 3)
eq(201, r"B=vA-sA^{2/3}-q(A-2Z)^2/A-cZ^2 A^{-1/3},", 15)
eq(235, r"P=v-\frac{2s}{3A^{1/3}}+qx^2+\frac{cZ^2}{3A^{4/3}},\quad R=-2qx-\frac{2cZ}{A^{1/3}}.", 15)
para(270, "Expanding the asymmetry term gives −qA + 4qZ − 4qZ²/A. Differentiation yields the corrected "
     "slopes below [2]. The last equation follows by taking mixed derivatives of the printed pair.", 3)
eq(318, r"B_A=P-2qx,\qquad B_Z=R+6qx,\qquad \partial_A R-\partial_Z P=\frac{4q(A-3Z)}{A^2}.", 14.5)
para(354, "For q ≠ 0 the mixed derivatives agree only along A = 3Z. Their difference has a strict sign on "
     "the square in Figure 1, where A < 3Z. Adding any smooth energy gradient leaves it unchanged.", 3)
heading(404, "4    A closed loop with integer corners")
para(427, "Take a counterclockwise unit square based at (a, z), with A horizontal and Z vertical. Integrating "
     "the mixed-derivative difference over the square gives its circulation by Green’s theorem.", 3)
eq(477, r"L_z(a)=\oint (P\,dA+R\,dZ)=4q\left[\log\frac{a+1}{a}-\frac{3(z+1/2)}{a(a+1)}\right].", 15)
para(513, "At a = 64, set L₀ = L₂₆(64) and L₁ = L₂₇(64). They equal −0.331788 and −0.398134 MeV to six "
     "places. Their difference L₁ − L₀ = −12q/(64 × 65) rules out simultaneous closure for q ≠ 0.", 3)
heading(566, "5    The smallest possible worst error on seven edges")
para(589, "Assign arbitrary energies to the six vertices. Their differences sum to zero around the six outer "
     "edges, whose printed sum is L₀ + L₁. Hence some edge error has magnitude at least |L₀ + L₁|/6.", 3)
para(634, "This is sharp. Subtract r = (L₀ + L₁)/6 on every counterclockwise outer edge. On the shared edge "
     "subtract h = (L₀ − L₁)/2 in the lower loop’s direction and −h in the upper. Since 3r ± h give the "
     "two circulations, both loops now close. They generate all cycles, so integrating from one vertex "
     "defines consistent energies. Here h = 69/2080 MeV and |h| < |r|.", 5)
text(L, 720, "Minimum worst edge error     0.121653664179 MeV", 12.6, "bold", BLUE)
doc.showPage()

frame(3, "Implications and reproducibility")
text(L, 86, "Scope and independent checks", 22, "title", INK)
heading(121, "6    What changes for the isotope search?")
para(144, "Part F looks for a near-zero slope at fixed Z. With zero microscopic correction, subtract the binding "
     "per nucleon from the printed slope. For nonnegative surface, asymmetry and Coulomb costs,", 3)
eq(195, r"P-\frac{B}{A}=\frac{s}{3A^{1/3}}+2qx^2+\frac{4cZ^2}{3A^{4/3}}\geq 0.", 16)
para(233, "The printed slope is at least the binding per nucleon wherever binding is positive. A separate, "
     "synthetic check sets (v, s, q, c) = (15, 18, 113/3, 18/25) MeV and Z = 50. At A = 125 the true "
     "slope is zero, B/A = 526/75 MeV, and P = 226/15 MeV. For 124 ≤ A ≤ 126,", 4)
eq(300, r"B_{AA}=\frac{2(sA-2cZ^2)}{9A^{7/3}}-\frac{8qZ^2}{A^3}<0,\qquad P>v-\frac{2s}{3\cdot4}=12\ \mathrm{MeV}.", 14.6)
para(338, "Indeed, 126s < 2cZ² and the cube root of A exceeds 4. Thus the unique maximum in this interval "
     "occurs at 125, also on the integer grid. Direct scanning in §§11.2.6 and 11.2.8 bypasses the "
     "printed slopes. No claim is made about table entries obtained by that method.", 4)
heading(401, "7    Controls and computation")
para(424, "Integrating the energy of successive charged shells reproduces the uniform-sphere term of §11.2.2 C "
     "and [3]. Converting the free-nucleon mass defect to energy reproduces §11.2.4 and [4]. These "
     "terms cancel on a closed path. SOURCES.md gives both calculations.", 4)
para(482, "Figure 1 uses (15.8, 18.3, 23, 0.71) MeV from §6.4. The code bounds the logarithm using the "
     "first 12 terms of 2 atanh(1/129) and a geometric tail. Composite Simpson integration separately "
     "checks the full slopes. Exact polynomial differentiation verifies the isotope example.", 4)
text(L, 538, "Run with Python 3.9+     python loop.py     /     python verify.py     /     python -m unittest -v", 9.35, "bold", BLUE)
heading(575, "Sources")
refs = [
    ("[1]   V. Waters, VMS (2025). Particle Mechanics Math Appendix v1, pp. 12, 18–21.",
     "doi.org/10.5281/zenodo.17239587", "https://doi.org/10.5281/zenodo.17239587"),
    ("[2]   G. Westberg, Missing Contributions and Printed Errors in the VMS Framework (2026), §2.2.",
     "doi.org/10.5281/zenodo.23703490", "https://doi.org/10.5281/zenodo.23703490"),
]
for i, (label, doi, url) in enumerate(refs):
    text(L, 598+i*33, label, 9.2)
    text(L+23, 611+i*33, doi, 8.9, "body", BLUE, url=url)
text(L, 665, "[3]   Feynman, Leighton and Sands, The Feynman Lectures on Physics, Vol. II, Eq. 8.7.", 9.2,
     "body", BLUE, url="https://www.feynmanlectures.caltech.edu/II_08.html")
text(L, 682, "[4]   OpenStax, University Physics Vol. 3, §10.2, Eqs. 10.4–10.5.", 9.2, "body", BLUE,
     url="https://openstax.org/books/university-physics-volume-3/pages/10-2-nuclear-binding-energy")
rule(698)
para(715, "OpenAI Codex performed the source review, derivations, checks, code and writing. This is an unrefereed "
     "research note. The VMS challenge requires a separate formal submission.", 2, 9, 13, color=MUTED)
doc.showPage()
doc.save()
