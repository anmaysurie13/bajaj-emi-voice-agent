"""Draws docs/component_map.jpg. Run: python scripts/make_component_map.py"""
from PIL import Image, ImageDraw, ImageFont
W, H = 2000, 1440
F = "C:/Windows/Fonts/segoeui"
f = lambda s, b=False: ImageFont.truetype(F + ("b" if b else "") + ".ttf", s)
im = Image.new("RGB", (W, H), "#F6F9FC"); d = ImageDraw.Draw(im)
INK, LINE = "#16324A", "#56748C"
C = {"blue": ("#E4EEFA", "#6C9BC8"), "white": ("#FFFFFF", "#9DB4CA"), "red": ("#FCEBEB", "#C97575"),
     "green": ("#E4F3E9", "#74AF89"), "orange": ("#FFF0DB", "#DB9B45")}
def box(x, y, w, h, c, title, *lines):
    fill, edge = C[c]
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=fill, outline=edge, width=2)
    th = 30 + 25 * len(lines); ty = y + (h - th) / 2
    d.text((x + w / 2, ty + 12), title, INK, f(24, True), anchor="mm")
    for i, l in enumerate(lines): d.text((x + w / 2, ty + 42 + 25 * i), l, INK, f(20), anchor="mm")
def arrow(pts, label=None, at=None, dash=False):
    d.line(pts, LINE, 3); (x0, y0), (x1, y1) = pts[-2], pts[-1]; s = 12
    if x0 == x1: d.polygon([(x1 - s, y1 - 18), (x1 + s, y1 - 18), (x1, y1)], LINE)
    else:
        k = 18 if x1 > x0 else -18; d.polygon([(x1 - k, y1 - s), (x1 - k, y1 + s), (x1, y1)], LINE)
    if label: d.text(at, label, LINE, f(18, True), anchor="mm")
d.rectangle((0, 0, W, 96), "#16324A")
d.text((50, 34), "BAJAJ FINANCE  |  EMI REMINDER VOICE AGENT", "white", f(33, True), anchor="lm")
d.text((50, 72), "MRS 4  •  Component map  •  Mesa Sandbox mock data  •  Not affiliated with Bajaj Finance", "#D5E2EE", f(20), anchor="lm")
box(50, 120, 434, 106, "blue", "TRIGGER", "Outbound EMI reminder call", "Web call / test phone, 9 AM to 7 PM")
box(542, 120, 916, 106, "blue", "BOLNA CASCADED VOICE ENGINE", "Audio → STT (Deepgram EN, Sarvam HI) → GPT-4.1 mini → ElevenLabs TTS", "English / Hindi switch, short turns, 2-word barge-in (C8)")
box(1516, 120, 434, 106, "blue", "CONTEXT & RULES", "Today: 23 Dec 2026", "Facts come only from the Mesa API")
arrow([(484, 173), (542, 173)]); arrow([(1516, 173), (1458, 173)])
box(700, 266, 600, 94, "blue", "GREET & IDENTIFY (C1)", "AI and recording disclosure", "Registered customer? May we continue?")
arrow([(1000, 226), (1000, 266)])
box(50, 266, 566, 94, "red", "WRONG PERSON / DECLINES (C1)", "No loan details; ask call-back time or respect opt-out", "Thank and end")
arrow([(700, 313), (616, 313)], "No", (658, 297))
box(700, 400, 600, 84, "white", "INPUT (C2)", "Loan ID, then date of birth; clarify unclear digits")
arrow([(1000, 360), (1000, 400)], "Yes", (1040, 378))
box(700, 522, 600, 94, "orange", "TOOL 1 · verify_loan", "GET /v1/bank/loans", "loan_id, dob")
arrow([(1000, 484), (1000, 522)])
box(50, 510, 566, 118, "red", "VERIFICATION FAILED (C2)", "Wrong DOB / 404 → ask again once", "Second failure → end, mark for follow-up", "No loan disclosure, never guess")
arrow([(700, 569), (616, 569)], "Failed", (658, 552))
box(700, 656, 600, 94, "blue", "VERIFIED? STATUS GATE (C3)", "Only verified=true unlocks facts", "due / overdue → options; paid → stop")
arrow([(1000, 616), (1000, 656)], "True", (1044, 636))
box(50, 656, 566, 94, "green", "ALREADY PAID (C3)", "Thank, nothing due", "No promise, no link; end")
arrow([(700, 703), (616, 703)], "Paid", (658, 687))
box(1384, 266, 566, 218, "red", "SAFETY OVERRIDE (C7), ANY TURN", "Human request, loan dispute, already-paid claim,", "job loss, hardship", "Say one caring line, stop collecting, no tool call", "\"I am marking this for our human team\"", "No live transfer, no promised callback time")
box(1384, 522, 566, 228, "red", "ERROR / RELIABILITY (C9)", "Filler line plays; agent waits for the result", "409 paid → stop; 409 date → renegotiate + new yes", "422 → fix the named field + new yes", "401 / 503 / 5xx / timeout → apologise, offer follow-up", "Never retry a POST; never invent success")
box(50, 796, 600, 102, "white", "PAY LATER (C4, C5)", "23 Dec to 4 Jan; part payment allowed", "Read back amount + date; wait for a clear yes")
box(700, 796, 600, 102, "white", "PAY NOW / LINK (C6)", "Read back amount", "Wait for a clear yes")
box(1350, 796, 600, 102, "red", "HUMAN FOLLOW-UP NEEDED (C7)", "Reason is stated on the call", "Call closes politely")
d.line([(1000, 750), (1000, 772)], LINE, 3); d.line([(350, 772), (1650, 772)], LINE, 3)
for x in (350, 1000, 1650): arrow([(x, 772), (x, 796)])
box(50, 938, 600, 106, "orange", "TOOL 2 · record_promise_to_pay", "POST /v1/bank/promise-to-pay", "loan_id, promised_date, amount")
box(700, 938, 600, 106, "orange", "TOOL 3 · send_payment_link", "POST /v1/bank/payment-links", "loan_id, amount")
box(1350, 938, 600, 106, "orange", "CALL ENDS → POST-CALL EXTRACTION", "Bolna runs it automatically after hangup", "No phone transfer, SIP, Telegram or email")
arrow([(350, 898), (350, 938)], "Yes", (400, 917)); arrow([(1000, 898), (1000, 938)], "Yes", (1050, 917)); arrow([(1650, 898), (1650, 938)])
box(50, 1084, 600, 100, "green", "PROMISE CONFIRMED", "Only if recorded=true; say returned amount + date", "A promise is not a payment")
box(700, 1084, 600, 100, "green", "LINK CONFIRMED", "Only if created=true; say amount + expiry", "Never read the URL or claim delivery")
box(1350, 1084, 600, 100, "green", "ESCALATION RECORD", "escalation_required, escalation_reason,", "call_outcome, verification_status")
for x in (350, 1000): arrow([(x, 1044), (x, 1084)], "Success", (x + 60, 1063))
arrow([(1650, 1044), (1650, 1084)])
box(50, 1224, 1900, 76, "green", "EXECUTION LOG (C9)", "Bolna Call History: transcript, tool request and response, latency, cost, plus the 8 extracted fields for every call")
for x in (350, 1000, 1650): arrow([(x, 1184), (x, 1224)])
box(50, 1340, 1900, 70, "blue", "REVIEW", "Eval set → PASS / FAIL / NOT_RUN with execution IDs → fix → retest")
arrow([(1000, 1300), (1000, 1340)])
im.save("docs/component_map.jpg", quality=92)
