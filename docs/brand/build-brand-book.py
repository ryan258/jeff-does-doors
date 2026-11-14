"""Build the printable Jeff Does Doors brand overview from the local asset kit."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from fontTools.ttLib import TTFont as VariableFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageOps
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
IMAGES = HERE.parent.parent / "static" / "images"
W, H = 612, 792
MARGIN = 48
CONTENT = W - 2 * MARGIN
INK = "#24201C"
SOFT = "#5E5248"
IVORY = "#F3EBDD"
BRIGHT = "#FAF5EC"
SAND = "#E8DCC7"
WALNUT = "#5A3524"
CLAY = "#97482A"
OCHRE = "#D39A32"
TAGLINE = "Every opening deserves someone who notices."


def register_fonts(folder):
    for alias, file, axes in [
        ("Jost", "Jost.ttf", {"wght": 400}),
        ("JostStrong", "Jost.ttf", {"wght": 600}),
        ("Newsreader", "Newsreader.ttf", {"opsz": 24, "wght": 400}),
    ]:
        font = instantiateVariableFont(VariableFont(ASSETS / "fonts" / file), axes)
        output = Path(folder) / f"{alias}.ttf"
        font.save(output)
        pdfmetrics.registerFont(TTFont(alias, output))


def box(canvas, x, top, width, height, color):
    canvas.setFillColor(HexColor(color))
    canvas.rect(x, H - top - height, width, height, fill=1, stroke=0)


def line(canvas, label, x, top, size, face="JostStrong", color=INK):
    canvas.setFont(face, size)
    canvas.setFillColor(HexColor(color))
    canvas.drawString(x, H - top - size, label)


def copy(canvas, body, x, top, width, size=12, color=INK, face="Jost"):
    style = ParagraphStyle(
        "brand", fontName=face, fontSize=size, leading=size * 1.36, textColor=HexColor(color)
    )
    paragraph = Paragraph(body, style)
    _, height = paragraph.wrap(width, H)
    paragraph.drawOn(canvas, x, H - top - height)
    return top + height


def logo(canvas, variant, x, top, width):
    path = ASSETS / "logos" / f"jeff-does-doors-{variant}.png"
    with Image.open(path) as image:
        height = width * image.height / image.width
    canvas.drawImage(str(path), x, H - top - height, width, height, mask="auto")


def photo(canvas, filename, x, top, width, height, centering=(0.5, 0.5)):
    with Image.open(IMAGES / filename) as source:
        image = ImageOps.fit(source.convert("RGB"), (round(width * 2), round(height * 2)), centering=centering)
    encoded = BytesIO()
    image.save(encoded, "JPEG", quality=88)
    canvas.drawImage(ImageReader(encoded), x, H - top - height, width, height)


def rule(canvas, top, color=CLAY):
    box(canvas, MARGIN, top, CONTENT, 0.8, color)


def page(canvas, key, title, category, page_number):
    box(canvas, 0, 0, W, H, IVORY)
    canvas.bookmarkPage(key)
    canvas.addOutlineEntry(title, key)
    line(canvas, category.upper(), MARGIN, 44, 11, color=CLAY)
    line(canvas, title, MARGIN, 65, 39)
    rule(canvas, 126)
    rule(canvas, 734, WALNUT)
    line(canvas, "Jeff Does Doors  /  Proposed brand standards", MARGIN, 747, 10, color=SOFT)
    line(canvas, str(page_number), W - MARGIN - 12, 747, 10, color=SOFT)


def cover(canvas):
    box(canvas, 0, 0, W, H, INK)
    canvas.bookmarkPage("cover")
    canvas.addOutlineEntry("Brand book", "cover")
    logo(canvas, "dark", 30, 38, 211)
    line(canvas, "Brand book", MARGIN, 143, 64, color=IVORY)
    line(canvas, "Interior sliding barn doors", MARGIN, 224, 21, face="Jost", color=IVORY)
    box(canvas, MARGIN, 271, 53, 3, OCHRE)
    photo(canvas, "barn-door-walnut.webp", 0, 304, W, 369, centering=(0.5, 0.2))
    line(canvas, "AI-generated concept", MARGIN, 684, 10, color=IVORY)
    line(canvas, "OWNER REVIEW  /  NOVEMBER 2026", MARGIN, 735, 11, color=OCHRE)
    canvas.showPage()


def positioning(canvas):
    page(canvas, "positioning", "Positioning and voice", "Strategy", 2)
    line(canvas, "A sliding door", MARGIN, 151, 50)
    line(canvas, "that fits the room.", MARGIN, 205, 50)
    copy(canvas, "Start with the opening, how you use the room, and what you’d like to change.",
         MARGIN, 280, 450, 22, face="Newsreader")
    rule(canvas, 361)
    for x, label, body in [
        (48, "Homeowners", "Lead with one specific interior opening. Ask what they want to change and how they need the room to work."),
        (316, "Referral partners", "Give designers, remodelers and suppliers a clear handoff for the work Jeff agrees to take."),
    ]:
        line(canvas, label, x, 381, 17)
        copy(canvas, body, x, 409, 230, 13)
    line(canvas, "The customer experience", MARGIN, 496, 17)
    for x, label, body in [
        (48, "Start with the room", "Discuss use, privacy and space beside the opening."),
        (223, "Consider the parts", "Bring the door, track, guide and finish into the same conversation."),
        (398, "Make scope plain", "Say who supplies what and what the work includes."),
    ]:
        line(canvas, label, x, 529, 12, color=CLAY)
        copy(canvas, body, x, 552, 154, 12)
    box(canvas, MARGIN, 629, CONTENT, 66, SAND)
    line(canvas, "Tell Jeff about your door", 65, 639, 16)
    line(canvas, TAGLINE, 65, 663, 15, face="Newsreader")
    canvas.showPage()


def marks(canvas):
    page(canvas, "logo", "Logo and artwork", "Identity", 3)
    for variant, background, text_color, x, top, label in [
        ("light", BRIGHT, INK, 48, 153, "Primary on light"),
        ("dark", INK, IVORY, 313, 153, "Reverse on dark"),
        ("black", "#FFFFFF", INK, 48, 312, "One color black"),
        ("white", WALNUT, IVORY, 313, 312, "One color white"),
    ]:
        box(canvas, x, top, 251, 146, background)
        logo(canvas, variant, x + 22, top + 15, 211)
        line(canvas, label, x + 16, top + 112, 12, color=text_color)

    logo(canvas, "roundel", 48, 485, 68)
    line(canvas, "Roundel", 130, 486, 17)
    copy(canvas, "Use for a profile avatar, favicon, or a compact mark beside the written name.",
         130, 513, 395, 13)
    rule(canvas, 584)
    line(canvas, "Clear space and scale", MARGIN, 599, 17)
    copy(canvas, "Reserve a quarter of the circle’s diameter on all four sides. The exported lockup "
                 "already includes that margin. Start at 180 CSS px or 1.75 in across for the full logo. "
                 "Use SVG masters for scaling and transparent PNGs for office and social tools.",
         MARGIN, 627, CONTENT, 13)
    canvas.showPage()


def palette_and_type(canvas):
    page(canvas, "palette", "Color and type", "Identity", 4)
    colors = [
        ("Espresso", INK, IVORY), ("Ivory", IVORY, INK), ("Walnut", WALNUT, IVORY),
        ("Ochre", OCHRE, INK), ("Clay", CLAY, IVORY), ("Sand", SAND, INK),
    ]
    for index, (name, color, text_color) in enumerate(colors):
        x = MARGIN + index % 3 * 175
        top = 153 + index // 3 * 77
        box(canvas, x, top, 166, 66, color)
        line(canvas, name, x + 11, top + 8, 14, color=text_color)
        line(canvas, color, x + 11, top + 32, 10, face="Jost", color=text_color)
    copy(canvas, "Espresso on Ivory measures 13.66:1. Clay on Ivory measures 5.41:1. "
                 "Espresso on Ochre measures 6.50:1. Use solid fields and pair status color with readable text.",
         MARGIN, 316, CONTENT, 13)
    rule(canvas, 383)
    line(canvas, "JOST  /  STRUCTURE AND ACTIONS", MARGIN, 409, 11, color=CLAY)
    line(canvas, "Plan around the opening.", MARGIN, 429, 36)
    copy(canvas, "Use Jost 400 for instructions and 500 or 600 for actions and headings.",
         MARGIN, 487, CONTENT, 13)
    line(canvas, "NEWSREADER  /  EDITORIAL", MARGIN, 555, 11, color=CLAY)
    line(canvas, "A detail worth noticing.", MARGIN, 575, 35, face="Newsreader")
    copy(canvas, "Use Newsreader 400 for short editorial lines. Keep instructions in the clear, "
                 "comfortable body size set for the destination.",
         MARGIN, 630, CONTENT, 13)
    canvas.showPage()


def imagery(canvas):
    page(canvas, "imagery", "Photography and proof", "Art direction", 5)
    for x, filename, label in [
        (48, "next-sculpted-oak-960.webp", "Show the room and direction of travel."),
        (313, "barn-door-hardware.webp", "Show the part that matters."),
    ]:
        photo(canvas, filename, x, 151, 251, 176)
        box(canvas, x, 327, 251, 28, INK)
        line(canvas, "AI-generated concept", x + 12, 331, 11, color=IVORY)
        copy(canvas, label, x, 370, 251, 15, face="JostStrong")
    rule(canvas, 412)
    line(canvas, "Capture the next real project", MARGIN, 431, 20)
    y = 468
    for label, detail in [
        ("Room", "Stand back and keep the opening and the wall beside it in frame."),
        ("Opening", "Show the door in use, including any relevant condition or obstacle."),
        ("Detail", "Photograph the hardware or finish that shaped the decision."),
        ("Final view", "Match the original angle and describe the work Jeff actually did."),
    ]:
        line(canvas, label, MARGIN, y, 12, color=CLAY)
        copy(canvas, detail, 137, y, 427, 12)
        y += 32
    box(canvas, MARGIN, 615, CONTENT, 82, SAND)
    copy(canvas, "Record the actual scope, image owner and permitted channels. Use permissioned "
                 "photography for case studies and proof-led advertising. Label concepts visibly in inspiration content.",
         64, 630, 484, 13)
    canvas.showPage()


def applications(canvas):
    page(canvas, "applications", "In use", "Brand applications", 6)
    line(canvas, "Business card", MARGIN, 151, 17)
    box(canvas, MARGIN, 185, 251, 142, WALNUT)
    logo(canvas, "dark", 63, 197, 175)
    line(canvas, "Interior sliding barn doors", 75, 283, 14, color=IVORY)
    box(canvas, 313, 185, 251, 142, SAND)
    line(canvas, "Tell Jeff about your door", 332, 207, 15)
    copy(canvas, "[Approved phone or email]<br/>[Short website URL]", 332, 242, 211, 13)
    line(canvas, "Front and back  /  3.5 × 2 in trim", MARGIN, 341, 11, color=SOFT)

    line(canvas, "Yard sign or vehicle panel", MARGIN, 392, 17)
    box(canvas, MARGIN, 426, 273, 205, INK)
    logo(canvas, "dark", 65, 446, 197)
    line(canvas, "Interior sliding barn doors", 78, 532, 17, color=IVORY)
    line(canvas, "[Short website URL or phone]", 78, 565, 13, color=OCHRE)
    copy(canvas, "Give the name, category and approved contact line room to read at the intended distance.",
         345, 447, 210, 15, face="Newsreader")
    copy(canvas, "Editable collateral also includes a project handout, a feed post, a story and an estimate cover.",
         345, 537, 205, 12)
    copy(canvas, "The examples use placeholders. Match the final color, trim, material and legibility to the actual supplier.",
         MARGIN, 665, CONTENT, 12, color=SOFT)
    canvas.showPage()


def rollout(canvas):
    page(canvas, "rollout", "Launch decisions", "Market and rollout", 7)
    for x, top, label, body in [
        (48, 152, "Strength", "A memorable name, a defined specialty and an existing workflow for discussing one opening."),
        (313, 152, "Weakness", "The specific offer, service area, contact path and authentic customer proof still need confirmation."),
        (48, 270, "Opportunity", "Show how one actual opening, its room and its hardware shaped the job."),
        (313, 270, "Threat", "Local custom shops, generalists, DIY kits and retailer installation offer customers several paths."),
    ]:
        box(canvas, x, top, 251, 103, SAND)
        line(canvas, label, x + 13, top + 9, 15)
        copy(canvas, body, x + 13, top + 35, 225, 12)
    rule(canvas, 399)
    line(canvas, "Confirm the offer first", MARGIN, 418, 19)
    copy(canvas, "Choose what Jeff will install, supply or fabricate. Set the actual territory and one working contact route. "
                 "Document who supplies the slab and hardware, then collect real work and permissions.",
         MARGIN, 451, CONTENT, 13)
    line(canvas, "Start with website and referrals", MARGIN, 528, 19)
    copy(canvas, "Use the approved service page, eligible business listing and trusted referrals to see which projects fit. "
                 "Track qualified inquiries and accepted work before paying for reach.",
         MARGIN, 562, CONTENT, 13)
    copy(canvas, "The full SWOT, 90-day marketing plan, channel copy, production notes and owner review checklist are in the brand kit.",
         MARGIN, 654, CONTENT, 12, color=SOFT)
    canvas.showPage()


def main():
    with TemporaryDirectory(prefix="jdd-brand-book-") as folder:
        register_fonts(folder)
        canvas = Canvas(str(HERE / "jeff-does-doors-brand-book.pdf"), pagesize=(W, H))
        canvas.setTitle("Jeff Does Doors Brand Book")
        canvas.setAuthor("Jeff Does Doors brand project")
        canvas.setCreator("Jeff Does Doors brand book source")
        canvas.setSubject("Proposed commercial identity and rollout for owner review")
        for render in (cover, positioning, marks, palette_and_type, imagery, applications, rollout):
            render(canvas)
        canvas.save()


if __name__ == "__main__":
    main()
