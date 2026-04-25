"""Generate the PowerPoint deck for the AI in Electrical Engineering presentation.

Each slide contains:
- a title
- 3-4 short on-screen bullets
- speaker notes containing the full word-for-word script and timing

Run: python3 build_pptx.py
Output: AI_in_Electrical_Engineering_Presentation.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

# ---------------------------------------------------------------------------
# Slide content
# ---------------------------------------------------------------------------

SLIDES = [
    {
        "type": "title",
        "title": "Artificial Intelligence in Electrical Engineering",
        "subtitle": (
            "A Dialectical Inquiry\n"
            "Programmable Electronics — Collège Montmorency\n"
            "Advanced English Oral Presentation"
        ),
        "bullets": [],
        "script": (
            "Good morning everyone. My name is [Your Name], and I am a "
            "second-year student in Electrical Engineering Technology, with a "
            "specialization in programmable electronics, C and C++ "
            "development, STM32 microcontrollers, and Altium PCB design. "
            "Today, I want to talk about something that is no longer science "
            "fiction, but a daily reality on every engineer's workstation: "
            "artificial intelligence."
        ),
        "time": "Time: ~0:28  |  Words: ~65",
    },
    {
        "type": "content",
        "title": "From Science Fiction to Daily Reality",
        "bullets": [
            "AI now writes our firmware, simulates our circuits, and routes our PCBs",
            "Powerful ally, or quiet threat?",
            "A classical dialectic: Thesis — Antithesis — Synthesis",
            "An honest look at our own profession",
        ],
        "script": (
            "Three years ago, asking a chatbot to write a working interrupt "
            "handler for an STM32 was practically a joke. Today, it generates "
            "one in a few seconds, and most of the time, it actually "
            "compiles. So the question becomes urgent: is artificial "
            "intelligence a powerful ally for our field, or a quiet threat to "
            "it? To answer that honestly, I will not give you a one-sided "
            "opinion. Instead, I will use a classical dialectic: thesis, "
            "antithesis, and finally, synthesis. Let us begin with the danger."
        ),
        "time": "Time: ~0:36  |  Words: ~85",
    },
    {
        "type": "content",
        "title": "Thesis — Why AI Is a Danger",
        "bullets": [
            "Two structural risks for electrical engineering",
            "Risk 1 — Junior technicians replaced by automation",
            "Risk 2 — Erosion of our fundamental analytical logic",
            "The hidden cost of efficiency",
        ],
        "script": (
            "The thesis I want to defend is that AI represents a real and "
            "structural danger for electrical engineering. I will not focus "
            "on dramatic, futuristic scenarios. I want to stay grounded in "
            "our daily reality, and I will concentrate on two specific "
            "risks: first, the disappearance of entry-level technical jobs, "
            "and second, something even more dangerous, the slow erosion of "
            "our analytical thinking."
        ),
        "time": "Time: ~0:28  |  Words: ~65",
    },
    {
        "type": "content",
        "title": "The Vanishing Apprentice",
        "bullets": [
            "Low-level firmware, GPIO setup, HAL drivers, CubeMX boilerplate",
            "Tasks AI now produces in seconds",
            "Industry quietly skipping the apprentice stage",
            "A broken pipeline of expertise",
        ],
        "script": (
            "Let us be concrete. Most of us, when we graduate, will not start "
            "as senior designers. We will start as junior technicians. We "
            "will write low-level firmware, configure GPIOs, set up timers, "
            "generate initialization code through STM32CubeMX, debug a noisy "
            "SPI bus, or clean up a HAL driver. These are exactly the tasks "
            "that large language models now perform in a matter of seconds, "
            "with surprising accuracy. A senior engineer equipped with a "
            "copilot tool no longer needs three juniors to handle the "
            "boilerplate. He needs one. Maybe none. The economic logic is "
            "brutal: if a tool produces a verified driver in thirty seconds, "
            "no manager will pay a salary for forty hours of the same work. "
            "The real danger is not only the loss of jobs, it is the loss of "
            "the apprentice stage itself. Without that stage, where do "
            "future senior engineers come from? You cannot become an expert "
            "without first being a beginner. AI is quietly cutting the "
            "bottom rung of our entire professional ladder."
        ),
        "time": "Time: ~1:15  |  Words: ~175",
    },
    {
        "type": "content",
        "title": "Outsourcing Our Reasoning",
        "bullets": [
            "Auto-routing in Altium, AI-assisted schematics, one-click simulation",
            "Outputs accepted without verification",
            "Loss of intuition for impedance, EMC, and signal integrity",
            "A profession that no longer understands its own designs",
        ],
        "script": (
            "The second risk is, in my view, even more serious. Modern "
            "design tools are becoming aggressively automated. Altium "
            "proposes auto-routing, AI-assisted component placement, and "
            "even generative schematic suggestions. Simulation software "
            "predicts thermal behavior and signal integrity in a single "
            "click. The temptation is enormous: press the button, and trust "
            "the result. But here is the problem. An engineer who never "
            "manually routes a differential pair will never develop a real "
            "intuition for impedance matching. A technician who never "
            "hand-calculates a low-pass filter will not detect it when the "
            "AI silently chooses the wrong cutoff frequency. Fundamental "
            "analytical logic — the kind we build through Kirchhoff's laws, "
            "Laplace transforms, and hours of debugging on an oscilloscope "
            "— cannot be downloaded. If we outsource our reasoning to a "
            "black box, we become operators of tools we no longer "
            "understand. And the day that tool is wrong, and it will be "
            "wrong, nobody in the room will be qualified to notice. That, "
            "to me, is the real danger: a generation of engineers who have "
            "stopped thinking."
        ),
        "time": "Time: ~1:17  |  Words: ~180",
    },
    {
        "type": "content",
        "title": "Antithesis — A Counter-Argument From the Field",
        "bullets": [
            "Based on an interview with M. Beaulieu, engineering professional",
            "AI is a tool, not a replacement",
            "Historical perspective: every revolution displaces and then creates",
            "A grounded, optimistic counterweight",
        ],
        "script": (
            "Now, the antithesis. To make sure I was not just defending my "
            "own pessimism, I interviewed an engineering professional, "
            "Mister Beaulieu, who has spent his career in industry. His "
            "perspective was strikingly calm, and it directly contradicts "
            "almost everything I just said. Let me give you his three main "
            "arguments."
        ),
        "time": "Time: ~0:24  |  Words: ~55",
    },
    {
        "type": "content",
        "title": "\"No Different From a Tractor or a Hammer\"",
        "bullets": [
            "A tool amplifies the operator, it does not replace them",
            "A hammer does not decide where to drive the nail",
            "AI does not define specifications or weigh trade-offs",
            "The human remains in command",
        ],
        "script": (
            "His first argument was very simple, almost disarming. He told "
            "me, and I quote: AI is no different from a tractor or a "
            "hammer. It is a tool. Nothing more. A hammer does not decide "
            "where to drive the nail. A tractor does not decide where to "
            "plow the field. And in exactly the same way, an AI does not "
            "decide what circuit to design, what specifications to meet, or "
            "what compromises to accept between cost, power consumption, "
            "and reliability. The tool amplifies the operator. It does not "
            "replace him. According to Mister Beaulieu, the engineers who "
            "panic about AI are the same kind of people who, two hundred "
            "years ago, would have panicked about the steam engine. The "
            "tool changes, but the role of the human — defining the "
            "problem and validating the solution — remains essential."
        ),
        "time": "Time: ~1:00  |  Words: ~140",
    },
    {
        "type": "content",
        "title": "From the Assembly Line to the Automobile",
        "bullets": [
            "Industrial revolution: robotics removed mind-numbing labor",
            "Eight hours of the same screw was never a \"good\" job",
            "The automobile destroyed the carriage industry — and created a far larger one",
            "Net effect: more interesting work, not less work",
        ],
        "script": (
            "His second argument was historical. He compared AI to two "
            "major past disruptions. First, the industrial revolution. "
            "Yes, assembly lines and industrial robotics removed entire "
            "categories of jobs. But which jobs? The job of screwing the "
            "same screw, in the same orientation, for eight hours straight. "
            "Mister Beaulieu was very direct: that was never a dignified "
            "job in the first place. Robotics did not destroy human work; "
            "it freed humans from mind-numbing repetition and pushed them "
            "toward design, maintenance, and supervision. His second "
            "example was the automobile. The automobile annihilated the "
            "horse-carriage industry, the stables, the blacksmiths, the "
            "carriage builders. But it created an industry that today "
            "employs tens of millions of people: mechanics, designers, "
            "logistics specialists, road engineers, and yes, electrical "
            "engineers working on electric vehicles. So, in his view, AI "
            "will not eliminate our profession. It will reshape it, and "
            "most likely expand it into directions we cannot yet predict."
        ),
        "time": "Time: ~1:09  |  Words: ~160",
    },
    {
        "type": "content",
        "title": "Regurgitation Is Not Judgment",
        "bullets": [
            "AI predicts the next most probable token, nothing more",
            "No genuine intuition, no conviction, no engineering judgment",
            "It cannot defend a design choice in front of a client",
            "Engineering remains a human discipline of judgment under uncertainty",
        ],
        "script": (
            "His third and final argument was the most technical. He "
            "insisted that current AI models do not actually think. They "
            "regurgitate. They predict the next most probable token based "
            "on what they have already seen. They have no opinion, no "
            "conviction, no engineering judgment. An AI cannot stand in "
            "front of a client and explain why a particular MOSFET is the "
            "right choice for a forty-eight-volt battery management system, "
            "and then defend that choice when the project manager pushes "
            "back. Engineering, he said, is fundamentally a human "
            "discipline of judgment under uncertainty, and judgment is "
            "something AI structurally cannot provide."
        ),
        "time": "Time: ~0:43  |  Words: ~100",
    },
    {
        "type": "content",
        "title": "Synthesis — Where the Truth Actually Lies",
        "bullets": [
            "Both sides are partially right",
            "The job is shifting, not disappearing",
            "But a deeper, generational danger remains",
            "My personal, honest position",
        ],
        "script": (
            "So where does the truth actually lie? Honestly, somewhere in "
            "the middle, but not in a comfortable place. Let me give you my "
            "synthesis in two parts. First, the practical reality of what "
            "is changing right now. Second, my personal, and I have to "
            "admit, less optimistic conclusion about where all of this is "
            "heading."
        ),
        "time": "Time: ~0:24  |  Words: ~55",
    },
    {
        "type": "content",
        "title": "From Producer to Verifier",
        "bullets": [
            "From writing code → to reviewing AI-generated code",
            "From manual routing → to validating AI-routed boards",
            "New core skill: critical verification of automated output",
            "The technician becomes a quality gatekeeper",
        ],
        "script": (
            "The practical reality is this. Mister Beaulieu is right that "
            "the profession will not vanish. But the everyday work of an "
            "electrical engineering technician is shifting in a profound "
            "way. Five years ago, my future job was to write firmware. "
            "Today, it is increasingly to read, verify, and correct "
            "firmware that an AI has written. Five years ago, it was to "
            "route a PCB. Today, it is to validate a board that the "
            "software has routed automatically. The core skill is no longer "
            "pure production. It is critical verification. The technician "
            "becomes a quality gatekeeper, the last line of defense between "
            "an automated system and a real-world product that has to "
            "actually work, safely, in the hands of a customer. That is a "
            "real, valuable, intellectually demanding role. So far, the "
            "antithesis seems to win. But here is where I have to be honest "
            "with you."
        ),
        "time": "Time: ~1:04  |  Words: ~150",
    },
    {
        "type": "content",
        "title": "The Generational Risk",
        "bullets": [
            "A gatekeeper must first understand what they are gatekeeping",
            "Why study Laplace transforms when AI solves them instantly?",
            "Within a few generations, fundamental knowledge could vanish",
            "We risk becoming users of a science we no longer master",
        ],
        "script": (
            "To verify AI's work, you must first be capable of doing that "
            "work yourself. A gatekeeper who does not understand the system "
            "has no real power to gatekeep. And this is exactly where my "
            "fear becomes existential. Today, I still learn Laplace "
            "transforms, transistor biasing, and assembly-level "
            "optimization, because my professors learned them, and they "
            "pass that knowledge down. But ask yourself, honestly: why "
            "would a student in fifteen or twenty years bother to memorize "
            "the equations of an RLC circuit, or the logic of a finite "
            "state machine, when an AI sits in their pocket and produces "
            "the answer in half a second, perfectly formatted? Why would "
            "they suffer through complex calculus, electromagnetism, or "
            "low-level C, when a model will do it for them, with no "
            "complaint? Within a few generations, I genuinely believe our "
            "fundamental knowledge will be lost. Not because AI replaces "
            "us, but because we will simply stop teaching what nobody is "
            "forced to learn. We will become users of a science we no "
            "longer master. And on that day, the tool will no longer be "
            "ours. We will belong to it."
        ),
        "time": "Time: ~1:24  |  Words: ~195",
    },
    {
        "type": "content",
        "title": "Tool Today, Dependency Tomorrow",
        "bullets": [
            "AI is, today, an extraordinary engineering tool",
            "It operates on the very faculty that defines us: reasoning",
            "Our responsibility — keep mastering the fundamentals",
            "Thank you — questions welcome",
        ],
        "script": (
            "To conclude: artificial intelligence is, today, an "
            "extraordinary tool, exactly as Mister Beaulieu described. But "
            "unlike a hammer or a tractor, it operates on the very faculty "
            "that defines us as engineers — our reasoning. Our "
            "responsibility, as the next generation of electrical "
            "engineering technicians, is therefore very simple: keep "
            "mastering the fundamentals, even when the machine offers to do "
            "it for us. Thank you. I will gladly take your questions."
        ),
        "time": "Time: ~0:30  |  Words: ~70",
    },
]

# ---------------------------------------------------------------------------
# Color palette (modern, technical, blue/charcoal)
# ---------------------------------------------------------------------------

DARK_BG       = RGBColor(0x0E, 0x1B, 0x2C)   # deep navy
ACCENT_BLUE   = RGBColor(0x2E, 0x9C, 0xF0)   # electric blue
ACCENT_AMBER  = RGBColor(0xF5, 0xA6, 0x23)   # warm amber for highlights
LIGHT_TEXT    = RGBColor(0xEA, 0xF1, 0xF8)
MUTED_TEXT    = RGBColor(0xB7, 0xC2, 0xD0)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)


def set_solid_fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def add_background(slide, prs):
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    set_solid_fill(bg, DARK_BG)
    bg.shadow.inherit = False


def add_accent_bar(slide, prs):
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0,
        Inches(0.0),
        Inches(0.18),
        prs.slide_height,
    )
    set_solid_fill(bar, ACCENT_BLUE)


def add_footer(slide, prs, page_number, total_pages):
    footer = slide.shapes.add_textbox(
        Inches(0.4),
        prs.slide_height - Inches(0.45),
        prs.slide_width - Inches(0.8),
        Inches(0.35),
    )
    tf = footer.text_frame
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = (
        f"AI in Electrical Engineering   |   Collège Montmorency   "
        f"|   Slide {page_number} / {total_pages}"
    )
    run.font.size = Pt(10)
    run.font.color.rgb = MUTED_TEXT
    run.font.name = "Calibri"


def build_title_slide(prs, slide_data, index, total):
    slide_layout = prs.slide_layouts[6]  # blank
    slide = prs.slides.add_slide(slide_layout)

    add_background(slide, prs)
    add_accent_bar(slide, prs)

    title_box = slide.shapes.add_textbox(
        Inches(0.8), Inches(2.0), prs.slide_width - Inches(1.6), Inches(2.0)
    )
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = slide_data["title"]
    run.font.size = Pt(46)
    run.font.bold = True
    run.font.color.rgb = WHITE
    run.font.name = "Calibri"

    accent_line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.8), Inches(3.95),
        Inches(1.4), Inches(0.08),
    )
    set_solid_fill(accent_line, ACCENT_AMBER)

    sub_box = slide.shapes.add_textbox(
        Inches(0.8), Inches(4.2), prs.slide_width - Inches(1.6), Inches(2.0)
    )
    stf = sub_box.text_frame
    stf.word_wrap = True
    for i, line in enumerate(slide_data["subtitle"].split("\n")):
        p = stf.paragraphs[0] if i == 0 else stf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = line
        run.font.size = Pt(20) if i == 0 else Pt(16)
        run.font.color.rgb = ACCENT_BLUE if i == 0 else MUTED_TEXT
        run.font.name = "Calibri"
        if i == 0:
            run.font.bold = True

    add_footer(slide, prs, index, total)
    add_speaker_notes(slide, slide_data)
    return slide


def build_content_slide(prs, slide_data, index, total):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    add_background(slide, prs)
    add_accent_bar(slide, prs)

    title_box = slide.shapes.add_textbox(
        Inches(0.6), Inches(0.35), prs.slide_width - Inches(1.2), Inches(0.9)
    )
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = slide_data["title"]
    run.font.size = Pt(32)
    run.font.bold = True
    run.font.color.rgb = WHITE
    run.font.name = "Calibri"

    underline = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.6), Inches(1.25),
        Inches(1.0), Inches(0.06),
    )
    set_solid_fill(underline, ACCENT_AMBER)

    bullets_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(1.7),
        prs.slide_width - Inches(1.4),
        prs.slide_height - Inches(2.6),
    )
    btf = bullets_box.text_frame
    btf.word_wrap = True

    for i, bullet in enumerate(slide_data["bullets"]):
        p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(14)

        marker = p.add_run()
        marker.text = "▸  "
        marker.font.size = Pt(24)
        marker.font.bold = True
        marker.font.color.rgb = ACCENT_BLUE
        marker.font.name = "Calibri"

        text_run = p.add_run()
        text_run.text = bullet
        text_run.font.size = Pt(22)
        text_run.font.color.rgb = LIGHT_TEXT
        text_run.font.name = "Calibri"

    time_box = slide.shapes.add_textbox(
        Inches(0.6), prs.slide_height - Inches(0.9),
        prs.slide_width - Inches(1.2), Inches(0.4),
    )
    ttf = time_box.text_frame
    p = ttf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run = p.add_run()
    run.text = slide_data["time"]
    run.font.size = Pt(11)
    run.font.italic = True
    run.font.color.rgb = ACCENT_AMBER
    run.font.name = "Calibri"

    add_footer(slide, prs, index, total)
    add_speaker_notes(slide, slide_data)
    return slide


def add_speaker_notes(slide, slide_data):
    notes_tf = slide.notes_slide.notes_text_frame
    notes_tf.text = "SPOKEN SCRIPT (word-for-word):"
    p = notes_tf.add_paragraph()
    p.text = ""
    p = notes_tf.add_paragraph()
    p.text = slide_data["script"]
    p = notes_tf.add_paragraph()
    p.text = ""
    p = notes_tf.add_paragraph()
    p.text = slide_data["time"]


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    total = len(SLIDES)
    for i, slide_data in enumerate(SLIDES, start=1):
        if slide_data["type"] == "title":
            build_title_slide(prs, slide_data, i, total)
        else:
            build_content_slide(prs, slide_data, i, total)

    out = "AI_in_Electrical_Engineering_Presentation.pptx"
    prs.save(out)
    print(f"Wrote {out} ({total} slides)")


if __name__ == "__main__":
    main()
