"""Builds pitch/Bajaj_EMI_Voice_Agent_Pitch.pptx. Run from the repo root."""
import json, os
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
NAVY, INK, GREY, BLUE, PALE, RED, GREEN, WHITE = [C.from_string(x) for x in ("17324A","22303C","5B6B78","0B5CAD","E8F0F8","FBE9E8","E3F2E8","FFFFFF")]
V = json.load(open("evals/voice_results.json", encoding="utf8")) if os.path.exists("evals/voice_results.json") else {}
D = json.load(open("pitch/details.json", encoding="utf8")) if os.path.exists("pitch/details.json") else {}
LINK = D.get("demo_link", "[demo link, added after the private-window check]")
p = Presentation(); p.slide_width, p.slide_height = I(13.333), I(7.5)

def text(s, x, y, w, h, lines, size=18, color=INK, bold=False, align=None, anchor=None):
    f = s.shapes.add_textbox(I(x), I(y), I(w), I(h)).text_frame; f.word_wrap = True
    if anchor: f.vertical_anchor = anchor
    for n, l in enumerate([lines] if isinstance(lines, str) else lines):
        q = f.paragraphs[0] if n == 0 else f.add_paragraph()
        if align: q.alignment = align
        q.space_after = Pt(6); r = q.add_run(); r.text = l
        r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(size), bold, color, "Segoe UI"
def slide(title, note="", src=""):
    s = p.slides.add_slide(p.slide_layouts[5]); t = s.shapes.title
    t.left, t.top, t.width, t.height = I(.7), I(.45), I(11.9), I(1.05); t.text = title
    t.text_frame.word_wrap = True; t.text_frame.vertical_anchor = MSO_ANCHOR.TOP
    q = t.text_frame.paragraphs[0]; q.alignment = PP_ALIGN.LEFT; r = q.runs[0]
    r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(30), True, NAVY, "Segoe UI"
    if src: text(s, .7, 6.85, 11.9, .45, src, 12, GREY)
    s.notes_slide.notes_text_frame.text = note
    return s
def box(s, x, y, w, h, head, body="", fill=PALE, size=15):
    b = s.shapes.add_shape(S.RECTANGLE, I(x), I(y), I(w), I(h)); b.fill.solid(); b.fill.fore_color.rgb = fill; b.line.fill.background()
    f = b.text_frame; f.word_wrap = True; f.vertical_anchor = MSO_ANCHOR.MIDDLE
    for n, (l, bd) in enumerate([(head, True)] + ([(body, False)] if body else [])):
        q = f.paragraphs[0] if n == 0 else f.add_paragraph(); q.alignment = PP_ALIGN.CENTER
        r = q.add_run(); r.text = l; r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(size if bd else size-1), bd, NAVY if bd else INK, "Segoe UI"
def arrow(s, x1, y1, x2, y2):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2)); c.line.color.rgb = GREY; c.line.width = Pt(1.75)
    ln = c.line._get_or_add_ln(); ln.append(ln.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd", {"type": "triangle"}))
def table(s, x, y, w, rows, widths, size=15, rh=.46):
    t = s.shapes.add_table(len(rows), len(rows[0]), I(x), I(y), I(w), I(rh*len(rows))).table
    for j, k in enumerate(widths): t.columns[j].width = I(k)
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = NAVY if i == 0 else (PALE if str(row[0]).startswith("*") else WHITE)
            r = c.text_frame.paragraphs[0].add_run(); r.text = str(v).lstrip("*"); r.font.name = "Segoe UI"
            r.font.size, r.font.bold, r.font.color.rgb = Pt(size), i == 0 or str(row[0]).startswith("*"), WHITE if i == 0 else INK

# 1
s = p.slides.add_slide(p.slide_layouts[6]); bg = s.background.fill; bg.solid(); bg.fore_color.rgb = NAVY
text(s, .9, 2.1, 11.5, 1.6, "An EMI reminder call that ends with a date or a payment link", 42, WHITE, True)
text(s, .9, 4.2, 11.5, 1.2, ["Voice agent for Bajaj Finance, pitched to the head of customer support", D.get("name", "Anmay Surie") + "  |  " + D.get("section", "[Section]")], 20, WHITE)
text(s, .9, 6.6, 11.5, .5, "Student project with mock data. Not affiliated with Bajaj Finance.", 13, WHITE)
# 2
s = slide("Routine reminder calls use up time that people need for hard cases", "Customer and loan counts are provisional company figures reported by Multibagg. The human cost is a vendor's published figure, so treat it as directional.", "Sources: Multibagg, Bajaj Finance Q2 FY27 update (provisional). Caller Digital, India cost guide, outsourced call centre (vendor figure).")
for i, (a, b) in enumerate([("128.85 million", "customers at 30 Sep 2026"), ("13.45 million", "new loans booked in that quarter"), ("Rs 55 to 75", "cost of one connected call by an outsourced caller")]):
    text(s, .7+i*4.1, 1.9, 3.9, .8, a, 32, BLUE, True); text(s, .7+i*4.1, 2.7, 3.7, .9, b, 17)
text(s, .7, 4.0, 11.9, 2.4, ["Who gets called: borrowers with an EMI due soon or already late.", "Why: to confirm the right person, state the due amount and agree a next step.", "Likely gaps (our assumption): missed identity checks, promises noted loosely, and little time left for hardship and disputes.", "How many reminder calls Bajaj Finance makes is not public. This pitch uses 10,000 a month (estimate)."], 18)
# 3
s = slide("Voice AI can finish the routine call and hand people the rest", "", "Rule source: Exotel guide to the RBI recovery directions, effective 1 January 2027.")
table(s, .7, 1.8, 11.9, [["In the call", "Today, by a person (our assumption)", "With the agent"], ["Identity check", "Depends on the caller", "No loan detail until the API says verified"], ["Promise to pay", "Typed in later", "Saved in the call after a clear yes"], ["Language", "Depends on who is free", "English and Hindi, switches mid-call"], ["Hardship, dispute", "Same queue as easy calls", "Agent stops and marks it for a person"], ["Record", "Sampled", "Transcript, tool data and outcome for each call"]], [2.5, 4.0, 5.4], 16, .58)
text(s, .7, 5.65, 11.9, 1, "Why now: RBI limits recovery calls to 8 AM to 7 PM. A rule set in software is easier to prove than one in a script.", 18)
# 4
def link(s, x, y, label, url):
    f = s.shapes.add_textbox(I(x), I(y), I(11.9), I(.6)).text_frame; f.word_wrap = True
    r = f.paragraphs[0].add_run(); r.text = label; r.font.size = Pt(20); r.font.name = "Segoe UI"; r.hyperlink.address = url
s = slide("Call the agent yourself, then hear one full call", "The recording is one real web call, execution 05dec4e5, made after the read-back fix. The 60-second cut starts at the loan ID and has no pauses removed.", "Recording: Bolna call 05dec4e5, 23 December 2026, web call with mock data. The voice is the student's own.")
text(s, .7, 1.7, 11.9, .5, "Live web call", 20, NAVY, True); link(s, .7, 2.15, LINK, LINK)
R = LINK + "recordings/"
text(s, .7, 3.0, 11.9, .5, "60-second recording: loan ID to saved promise", 20, NAVY, True); link(s, .7, 3.45, R + "final_call_60s.mp3", R + "final_call_60s.mp3")
text(s, .7, 4.3, 11.9, .5, "Full call, 77 seconds", 20, NAVY, True); link(s, .7, 4.75, R + "final_call_full.mp3", R + "final_call_full.mp3")
text(s, .7, 5.65, 11.9, 1.1, ["To try it: loan ID LN-300303, born 9 September 1982. Say you can pay 5,000 rupees on 31 December, then yes."], 18)
# 5
s = slide("Every action needs a verified borrower and a clear yes", "Edge cases shown: wrong person, already paid, hardship or dispute.")
for i, (a, b, f) in enumerate([("Greet", "AI, recording, consent", PALE), ("Verify", "Loan ID and birth date", PALE), ("State EMI", "Amount and due date", PALE), ("Read back", "Date and amount", PALE), ("Clear yes", "Then one save", GREEN), ("Confirm", "Promise or link", GREEN)]):
    box(s, .7+i*2.02, 2.0, 1.75, 1.3, a, b, f)
    if i < 5: arrow(s, .7+i*2.02+1.75, 2.65, .7+(i+1)*2.02, 2.65)
for x, sx, a, b in [(.7, 1.575, "Wrong person, or two failed checks", "No loan detail is said. Ask for a call-back time, or mark for follow-up."), (4.75, 5.615, "Already paid", "Thank the borrower, say nothing is due and end. No promise or link."), (8.8, 9.655, "Hardship, dispute, wants a person", "Works at any step. Stop collecting and save the reason after the call.")]:
    box(s, x, 4.4, 3.75, 1.6, a, b, RED); arrow(s, sx, 3.3, sx, 4.4)
text(s, .7, 6.25, 11.9, .5, "\"Maybe\" is not a yes. The agent asks once more, then ends without saving.", 17)
# 6
s = slide("One managed platform, three API tools, no new backend", "Agent ID 86a5cf5a-0c3d-4d99-84b7-cf167f5eea4d. Bolna asks agents to leave GPT-4.1 mini by 31 December 2026.", "Bolna asks agents to leave GPT-4.1 mini by 31 December 2026, so the pilot starts with a model change and a full retest.")
for i, (a, b) in enumerate([("Speech to text", "Deepgram nova-3 English, Sarvam Hindi"), ("Language model", "GPT-4.1 mini, temperature 0.3"), ("Text to speech", "ElevenLabs, one voice family"), ("After the call", "8 fields saved by Bolna")]):
    box(s, .7+i*3.05, 1.8, 2.75, 1.4, a, b, PALE, 16)
    if i < 3: arrow(s, .7+i*3.05+2.75, 2.5, .7+(i+1)*3.05, 2.5)
table(s, .7, 3.6, 11.9, [["Tool", "What it does", "When"], ["verify_loan", "Checks loan ID and birth date", "Before any loan detail"], ["record_promise_to_pay", "Saves one date and amount", "Only after a clear yes"], ["send_payment_link", "Creates one link, never read aloud", "Only after a clear yes"]], [3.4, 4.8, 3.7], 16, .5)
text(s, .7, 5.85, 11.9, .9, "Handoff: no live transfer. Reason, outcome and verification status are saved with the call for the human team.", 17)
# 7
s = slide("The main voice paths work, and three faults are still open", "Voice: 18 attempts, 17 connected, 13 complete. Results are the latest per scenario out of 23. The part-payment call failed first, was fixed, and passed one retest. Partial means the call was right but the record or a Hindi save was not. Chat: 20 of 23 pass.", "Source: Bolna execution logs, 23 December 2026. Turn = final transcript to first agent audio, 96 turns. It leaves out the 250 ms endpointing wait and network.")
n = lambda v: str(sum(x["result"] == v for x in V.values()))
table(s, .7, 1.65, 6.1, [["23 scenarios", "Voice", "Chat"], ["Pass", n("PASS"), "20"], ["Partial", n("PARTIAL"), "0"], ["Fail", n("FAIL"), "0"], ["Not run", str(23-len(V)), "3"]], [3.1, 1.5, 1.5], 16, .47)
table(s, 7.1, 1.65, 5.5, [["Latency on voice calls", "Median", "Worst"], ["Voice turn", "724 ms", "1,508 ms"], ["Language model", "422 ms", "825 ms"], ["API tool call", "546 ms", "652 ms"]], [2.7, 1.3, 1.5], 16, .47)
text(s, .7, 4.2, 11.9, 2.5, ["17 connected calls. No promise or link was saved without a yes.", "Fixed: one read-back said 30 December, but 31 was saved. The retest matched.", "Still to fix: the agent once gave a sample loan ID before verification.", "Still to fix: verification status was wrong in 3 of 16 call records.", "Still to fix: background speech once led to a call-back note nobody asked for."], 17)
# 8
s = slide("At 10,000 calls a month the agent pays back in about two months", "10,000 x 11.04 = 1,10,400. 3,000 x 65 = 1,95,000. Total 3,05,400. If only 40% of calls close without a person, net saving is about Rs 49,600 and payback about 10 months.", "Sources: Bolna pricing, Rs 5.52 a minute all-in. Caller Digital, Rs 55 to 75 per connected call (vendor figure). Estimates are marked.")
table(s, .7, 1.8, 7.2, [["Per month", "Rs"], ["All human: 10,000 x Rs 65", "6,50,000"], ["Agent, plus 30% passed to a person", "3,05,400"], ["Running and review team (estimate)", "1,00,000"], ["*Net saving", "2,44,600"], ["One-time setup (estimate)", "5,00,000"], ["*Payback", "About 2 months"]], [5.0, 2.2], 16, .56)
for y, a, b in [(1.65, "Rs 18", "AI cost per resolved call in our tests: Rs 128 spent, 7 resolved"), (3.05, "Rs 16", "Planning figure: 2 minutes, 70% resolved (both estimates)"), (4.45, "Rs 65", "Human cost per connected call, midpoint")]:
    text(s, 8.4, y, 4.3, .7, a, 32, BLUE, True); text(s, 8.4, y+.6, 4.3, .8, b, 15)
text(s, .7, 5.95, 11.9, .8, "If only 40% are resolved, payback takes about 10 months. The pilot must measure this first.", 18, NAVY, True)
# 9
s = slide("Three risks matter most, and one control still needs a fix", "", "Source: Bolna execution logs, 23 December 2026.")
table(s, .7, 1.8, 11.9, [["Risk", "Control", "Evidence"], ["Loan details reach the wrong person", "Nothing is said before the API returns verified", "Wrong birth date and third-party calls pass; a sample ID was said once"], ["Money action without consent", "Read-back, clear yes, one save, no automatic retry", "No save without a yes; 1 of 6 read-backs was wrong, now fixed and retested once"], ["Pressure on a borrower in difficulty", "Stops collecting at once and marks for a person", "Flag and reason right in 3 of 3 escalations; disputes tested in chat only"]], [3.6, 4.5, 3.8], 17, .85)
text(s, .7, 5.5, 11.9, 1.1, "Still open: hosting region and retention for call data, and a tested move to a new language model.", 18)
# 10
s = slide("Ask: approve a 4-week pilot of 1,000 calls", "All targets are proposals, marked as estimates. Compare against a human control group on the same kind of loans.", "Targets are our proposals, not industry benchmarks.")
for i, (a, b) in enumerate([("Week 1", "Fix the three open issues, change the model, retest"), ("Week 2", "100 calls, every call reviewed"), ("Week 3", "400 calls, compare with human callers"), ("Week 4", "500 calls, decide")]):
    box(s, .7+i*3.05, 1.8, 2.75, 1.35, a, b, PALE, 16)
    if i < 3: arrow(s, .7+i*3.05+2.75, 2.47, .7+(i+1)*3.05, 2.47)
table(s, .7, 3.5, 11.9, [["Measure", "Go", "No-go"], ["Calls resolved without a person (main measure)", "60% or more", "Below 40%"], ["Loan details to the wrong person, or a save without a yes", "0", "1 or more"], ["Read-back matches what is saved", "Every call", "Any mismatch"], ["Median voice turn", "Under 1.5 seconds", "Over 2.5 seconds"]], [6.5, 2.7, 2.7], 16, .52)
text(s, .7, 6.1, 11.9, .8, "In between: fix and extend by two weeks. We need a pilot owner, 1,000 consented borrowers, sandbox access and a follow-up team.", 17)
p.save("pitch/Bajaj_EMI_Voice_Agent_Pitch.pptx")
