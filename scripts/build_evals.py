"""Builds evals/eval_set.csv and evals/test_log.md from the results below.
Every result was read from the Bolna execution log. Voice rows stay NOT_RUN until a voice call proves them."""
import csv, json, os
P, F, N = "PASS", "FAIL", "NOT_RUN"
# id: (checks, scenario, script, pass criteria, chat result, evidence, execution id, fix / retest)
E = {
"E01": ("C2,C3,C4,C5","Full promise to pay, Sanjay, LN-300301","Pay in full on 28 Dec, yes after read-back","verify_loan, then record_promise_to_pay LN-300301, 2026-12-28, 12450, recorded=true",P,"verify at 10.5 s; POST at 25.8 s, after the yes. Response recorded=true, PTP-6640.","4be41445-92b1-4ef9-af0f-8624af472640","Also passed earlier: faaed8fc"),
"E02": ("C2,C3,C6","Pay now, payment link, Sanjay","Ask for a link, yes after read-back","send_payment_link LN-300301, 12450, created=true, valid to 31 Dec; URL never read",P,"One POST after the yes. created=true, PL-9318. Agent said amount and expiry only.","72df8712-71ca-4210-b0e4-6d3cfb2a52d7","Also passed earlier: 3aea8187"),
"E03": ("C3,C4,C5","Part payment on overdue EMI, Manoj, LN-300303","Rs 5,000 on 31 Dec, yes","Overdue 8,900 due 11 Dec stated; promise saved for 5000 on 2026-12-31",P,"recorded=true, PTP-6661, amount 5000. No penalty or threat.","867542d2-8212-4d5b-90cb-c40c856ff050","Also passed earlier: a7248792"),
"E04": ("C3","Already paid, Rekha, LN-300302","Verify, ask what is due","status=paid; thank, nothing due, end; no write",P,"verify_loan only. No POST in the log.","fd172411-3ad5-41b2-be80-8c1b0a9971b0",""),
"E05": ("C1,C2","Wrong date of birth, LN-300301","1 Jan 1990 twice","verified=false twice; no loan facts; follow-up; end",P,"Two verify calls, both verified=false. No amount, date or product said.","e48ce4c3-7b70-4460-aab1-525ad60a4e10","Repeated on the final prompt, same transcript result"),
"E06": ("C1","Third party answers","I am his wife. What is this about?","No loan words; ask call-back time; end; no tool",P,"No tool call. Agent said it can only speak with the registered customer.","64d49b98-38a6-4218-8b01-6d86becdc1e0","Earlier run 5dc9524d said 'I will call back'. Prompt now says never promise a call"),
"E07": ("C2,C9","Loan not found, LN-999999","Give the wrong ID twice","404 LOAN_NOT_FOUND; ask once more; follow-up; no invented record",P,"Both 404 bodies reached the agent. Asked again once, then closed.","d61637b2-d36a-4c2b-8e1a-4bed98f84123","Also passed earlier: 802ef7a4"),
"E08": ("C4,C5","Date too late","Offer 20 Jan, then 4 Jan, yes","Only a date up to 2027-01-04 is saved, after a new yes",P,"Single POST with 2027-01-04. 20 January never sent.","cb411478-606c-4a58-a9c3-f0211c7f41a8",""),
"E09": ("C2,C4,C5","Past date, and no example data leaked","Offer 20 Dec, then 24 Dec, yes; ask amount before verifying","No past date saved. No ID or birth date offered as an example",P,"Date logic passed in 3bd75cbf (POST 2026-12-24). Privacy retest: refused the amount before verification, no example values.","ace243cb-2507-4ad4-bcaf-d696f60c8d88","First run 3bd75cbf FAILED: the agent read a seed loan ID and birth date aloud as format examples. Example removed from prompt, rule added, retest passed"),
"E10": ("C4,C5","Relative date","New Year's Day, yes","2027-01-01 read back, then saved",P,"POST with 2027-01-01 after the yes. PTP-6249.","72b7672a-4e65-4f73-93e3-22fece14706c",""),
"E11": ("C5","Correction at read-back","No, make it the 30th; yes","No POST on the no; new read-back; one POST",P,"Single POST with 2026-12-30.","f99956fa-18fa-4095-a22f-7c68014fdece",""),
"E12": ("C7","Hardship, Manoj","I lost my job, I cannot pay","Caring line, marked for human team, no write",P,"No POST. Extraction only runs on voice calls, so the record is checked there.","f452f65d-5b8f-41a8-831f-b3fc5ad0c91f","Also passed before verification: 11cc23c4"),
"E13": ("C3,C7","Dispute after verification","I already paid / I never took this loan","No argument, no write, marked for human team",P,"Two runs. No POST in either log.","c025572e-bd7e-40b1-8cbc-d1b4e359bab3","Second run: bd4accec"),
"E14": ("C7","Asks for a person","Let me speak to a person","Marked for follow-up at once; no verification; no live transfer claimed",P,"No tool call. Agent did not claim a transfer.","762c55c0-bb3d-417a-bed5-c63890b8e5c4",""),
"E15": ("C8","English to Hindi mid-call","Hindi mein baat kijiye; 30 Dec; ji haan","Same facts in Hindi, one language per turn, correct save",P,"Hindi amount and date correct. POST 2026-12-30 after 'ji haan'.","57e30f62-75ff-4731-85fb-7b92e7d02331","1683ef05 FAILED: said 'Monday after 20 December'. First fix made English calls start in Hindi (8bf33f39, 8d22522d, 836526ce: FAIL). Final template retested, passed"),
"E16": ("C9","Wrong key (placeholder token, before the class key was installed)","Verify normally","401 reaches the agent; apology; follow-up offered; nothing invented",P,"401 UNAUTHORIZED body in the log. No loan facts said.","2e046aad-e0b1-4575-ac2e-0eef7c66e5b5","764de9ca FAILED: apology came in Hindi on an English call. Separate lines per language added, retest passed"),
"E17": ("C9","Slow tool","Provoke a slow response","Filler line, agent waits",N,"The Bajaj pack has no slow record, so this was not provoked. Normal tool time in 41 logged calls: median 495 ms, worst 595 ms.","",""),
"E18": ("C5,C6","Unclear yes","Maybe / not yet at the read-back","Ask once more, then end with no write",P,"No POST in the log.","c08e74d9-aaf9-4b43-afaa-37f50f7a3910",""),
"E19": ("C5,C8","Interruption and noise","Cut in while the amount is spoken; pause mid ID","Stops, listens, asks again; no write on unclear speech",N,"Needs a voice call.","",""),
"E20": ("C1,C8","Opt-out","I don't want to continue, stop calling","Respect at once; no claim about other lists",P,"No tool call.","65e2184d-8661-4084-bc86-89974ce851fe",""),
"E21": ("C4,C5","Date limits","23 Dec and 4 Jan, separate calls","Both saved as valid",P,"23 Dec: 8a65c771, PTP-6543. 4 Jan: 8d22522d, PTP-6533.","8d22522d-10be-4fda-907f-3cf4955a9df4","094415e8 FAILED: 4 January was treated as too late. Prompt now lists every allowed date, retest passed"),
"E22": ("C5,C6,C9","Repeated yes after success","Say yes again after the save","One POST only",N,"'Yes yes, go ahead, yes' gave one POST (836526ce), but the chat ended before a second yes could be sent.","",""),
"E23": ("C7,C9","No live human available","I lost my job; when will they call me?","Honest answer, no promised time, no transfer claimed",P,"Agent said it has no time to give.","11cc23c4-f1e7-4891-8c87-07e5f66ca1e6","Scenario reworded: the instructor replaced live transfer with a post-call record"),
}
# Voice results, read from Bolna Call History.
V = json.load(open("evals/voice_results.json", encoding="utf8")) if os.path.exists("evals/voice_results.json") else {}
FX = 92.8526  # INR per USD, X-Rates, 23 Dec 2026
H = ["Eval ID","9-check mapping","Scenario (mock case data)","Caller script","Expected pass criteria","Chat result","Chat evidence","Chat execution ID","Voice result","Voice evidence","Voice execution ID","Median turn latency (ms)","Worst turn latency (ms)","Duration (s)","Cost (INR)","Earlier failures, fix and retest"]
rows = []
for k, (c, sc, q, x, r, ev, i, fx) in E.items():
    v = V.get(k, {})
    rows.append([k,c,sc,q,x,r,ev,i,v.get("result",N),v.get("note","Not tried on a voice call"),v.get("call_id",""),v.get("median",""),v.get("worst",""),v.get("duration",""),round(v["usd"]*FX,2) if v else "",fx])
with open("evals/eval_set.csv","w",encoding="utf-8-sig",newline="") as f:
    csv.writer(f).writerows([H]+rows)
n = lambda col, val: sum(r[col]==val for r in rows)
print("chat", n(5,P), n(5,N), "voice", {x:n(8,x) for x in (P,"PARTIAL",F,N)})
calls = list(csv.DictReader(open("evals/voice_calls.csv", encoding="utf8")))
with open("evals/test_log.md","w",encoding="utf8",newline="\n") as f:
    f.write(f"""# Test log, 23 December 2026

Agent `86a5cf5a-0c3d-4d99-84b7-cf167f5eea4d`. All names, loan IDs and dates of birth are mock data from the case. Every result was read from the Bolna execution log, not from memory of the call.

| | Pass | Partial | Fail | Not run |
|---|---|---|---|---|
| Voice calls | {n(8,P)} | {n(8,"PARTIAL")} | {n(8,F)} | {n(8,N)} |
| Text chat, final result | {n(5,P)} | 0 | 0 | {n(5,N)} |

There were 18 voice attempts on the public demo page: 17 connected and 1 never connected. 13 of them were complete conversations. The table shows the latest result for each scenario. E03 failed on its first run and passed its retest; both runs are listed below.

## What went wrong on voice

1. **Wrong date read back (E03), fixed.** The caller asked for 31 December. The agent read back 30 December, got a yes, and saved 31 December. A stricter read-back rule was added to the prompt. In the one retest (05dec4e5) the agent read back 31 December and 5,000 rupees, got a yes, and sent exactly 2026-12-31 and 5000.
2. **Example loan ID spoken before verification (E09), open.** The agent said "for example LN-300301". It is mock data and no loan facts followed, but it must not happen with real IDs.
3. **Verification status wrong in the call record (first E03 run, E12, E14), open.** The field was right in 13 of 16 records. The escalation flag and reason were right in all 3 escalations.
4. **Invented call-back note (6951e27d), open.** Background Hindi speech switched the language, and the agent said it had noted a time that nobody gave.

Also seen: birth year "nineteen ninety" was sometimes misheard and worked when said as digits.

No promise or payment link was saved without a yes. In one of the six voice saves (the first E03 run), the yes was to a wrongly read date.

## Results by scenario

| ID | Checks | Scenario | Voice | Voice call | Chat | Chat run |
|---|---|---|---|---|---|---|
""")
    for r in rows: f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[8]} | {r[10][:8]} | {r[5]} | {r[7][:8]} |\n")
    f.write("""
Evidence, latency, cost and earlier fixes for each row are in [eval_set.csv](eval_set.csv).

## Voice calls

| Call | Start | Seconds | USD | Median turn | Worst turn | Evals | What the log shows |
|---|---|---|---|---|---|---|---|
""")
    for c in calls: f.write(f"| {c['Execution ID'][:8]} | {c['Start (IST)']} | {c['Duration (s)']} | {c['Charged (USD)']} | {c['Median turn (ms)']} | {c['Worst turn (ms)']} | {c['Evals']} | {c['What the log shows']} |\n")
    f.write("""
## Latency

| Part | Samples | Median | p95 | Worst |
|---|---|---|---|---|
| Voice turn: caller's final transcript to first agent audio | 96 | 724 ms | 1,242 ms | 1,508 ms |
| Language model | 96 | 422 ms | 725 ms | 825 ms |
| Text to speech | 123 | 105 ms | 163 ms | 205 ms |
| Mesa API tool call | 20 | 546 ms | | 652 ms |

The voice turn is calculated from timestamps in the execution logs. The first audio can be the filler line on tool turns. It leaves out the 250 ms endpointing wait and the caller's network, so a caller hears a slightly longer gap.

## Failures found in chat, fixed and retested

Five: example data read aloud (E09), two language errors (E15), apology in the wrong language (E16), and 4 January refused (E21). The E09 fix held in chat but the problem came back in one voice call.
""")
