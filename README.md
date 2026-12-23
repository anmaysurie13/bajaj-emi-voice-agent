# Bajaj Finance EMI reminder voice agent

Nisha is an outbound voice agent built in Bolna. She verifies the borrower, says what is due, then records one payment promise or creates one payment link, only after a clear yes. She speaks English and Hindi.

Class project for Mesa School of Business. It uses mock data and is not affiliated with Bajaj Finance.

- **Agent ID:** `86a5cf5a-0c3d-4d99-84b7-cf167f5eea4d`
- **Talk to the agent:** [open the demo page](https://anmaysurie13.github.io/bajaj-emi-voice-agent/) and allow the microphone. The `pk_` key in that page is Bolna's public widget key: it works only on this domain and is capped at 60 calls a day
- **Hear a call:** [60-second cut](https://anmaysurie13.github.io/bajaj-emi-voice-agent/recordings/final_call_60s.mp3) or [the full call](https://anmaysurie13.github.io/bajaj-emi-voice-agent/recordings/final_call_full.mp3), a part payment promised for 31 December. An [earlier full-payment call](https://anmaysurie13.github.io/bajaj-emi-voice-agent/recordings/full_call_promise_to_pay.mp3) is kept too
- **Results:** [evals/test_log.md](evals/test_log.md), [evals/eval_set.csv](evals/eval_set.csv) and [evals/voice_calls.csv](evals/voice_calls.csv)
- **Cost and business case:** [docs/one_pager.md](docs/one_pager.md)
- **Pitch deck:** [Google Slides](https://docs.google.com/presentation/d/1AJ8IifzMUW7LovrcnETXT011BczU7wUirCX8ElNIyK4/edit?usp=sharing), or the files in [pitch/](pitch/)

## Results in short

| | Pass | Partial | Fail | Not run |
|---|---|---|---|---|
| Voice, 17 connected calls | 9 | 3 | 1 | 10 |
| Text chat | 20 | 0 | 0 | 3 |

These are the latest results. The part-payment call (E03) failed first, was fixed, and passed its one retest.

Median voice turn is 724 ms and the worst is 1,508 ms, over 96 turns. See the [test log](evals/test_log.md) for how that is measured.

![Component map](docs/component_map.jpg)

## Set up the agent

1. In Bolna Agent Studio, create an agent with the **Cascaded** voice engine.
2. Paste the welcome message and hangup prompt from [agent/welcome_and_hangup.md](agent/welcome_and_hangup.md), and the prompt from [agent/system_prompt.md](agent/system_prompt.md).
3. Apply the settings below.
4. In **Tools**, add the three custom functions from [tools/](tools/). Replace `<CLASS_KEY>` with the class key inside Bolna only. Never commit it.
5. In **Extractions**, add the category described under "Human follow-up".
6. Save, then test with Chat and Web Call.

| Setting | Value |
|---|---|
| LLM | OpenAI gpt-4.1-mini, temperature 0.3, 300 tokens |
| English | Deepgram nova-3, ElevenLabs Turbo v2.5 voice "Tripti - Calm and Experienced" |
| Hindi | Sarvam saaras:v3, ElevenLabs voice "Tripti - Calm and Clear" |
| Language switch | Requested or auto detected |
| Endpointing, linear delay | 250 ms, 400 ms |
| Interruption | 2 words |
| Silence | Nudge at 6 s, hang up at 10 s. Call limit 300 s |
| Calling hours | 9 AM to 7 PM (Bolna's earliest option; inside the 8 AM to 7 PM rule) |

## The three tools

Base URL: `https://api-production-ace1b4c4.up.railway.app/v1`

| Tool | Request | When it runs |
|---|---|---|
| [verify_loan](tools/verify_loan.json) | `GET /bank/loans` with loan_id, dob | After both are given. Nothing about the loan is said before `verified: true` |
| [record_promise_to_pay](tools/record_promise_to_pay.json) | `POST /bank/promise-to-pay` with loan_id, promised_date, amount | After the date and amount are read back and the caller says yes |
| [send_payment_link](tools/send_payment_link.json) | `POST /bank/payment-links` with loan_id, amount | After the amount is read back and the caller says yes |

Each tool has a filler line. A 401, 5xx or timeout gets an apology and a follow-up offer. The two POST tools are never retried automatically.

The API accepts an amount above the EMI (tested with 99,999), so the prompt refuses it.

## Human follow-up

The instructor replaced live transfer with a post-call step. There is no phone transfer, SIP, Telegram or email. When a caller asks for a person, disputes the loan, says they already paid, or cannot pay, the agent stops collecting, says it is marking the call for the human team, and closes.

After a voice call ends, Bolna runs the extraction category **EMI Call Outcome** and saves these fields with the call: `verification_status`, `call_outcome`, `escalation_required`, `escalation_reason`, `promise_date`, `promise_amount`, `payment_link_created`, `callback_time`. No webhook is set up, so a person has to read them in Call History. Extraction does not run on text chats.

Checked on 16 voice calls: the escalation flag and reason were right in all 3 escalations. `verification_status` was wrong in 3 of 16 records, so read the `verify_loan` result in the execution log until this is fixed.

## The nine checks

| Check | How it is met |
|---|---|
| C1 Right person | AI and recording disclosure, identity and consent asked first |
| C2 Verify first | No loan facts before `verified: true`; two attempts |
| C3 Status | Paid, due and overdue taken only from the API |
| C4 Dates | 23 December 2026 to 4 January 2027 |
| C5 Clear yes | Read-back, then a clear yes, then one POST |
| C6 Link | Amount and expiry said; the URL is never read |
| C7 Human | Post-call record with reason, outcome and verification status |
| C8 Voice | Short turns, English and Hindi, 2-word interruption |
| C9 Failure | 401, 404, 409, 422 and 5xx handled; nothing invented |

## Known limits

Found on voice calls and fixed:

- One read-back said 30 December when the caller had asked for 31 December, and the API saved 31 December. A stricter read-back rule was added to the prompt. One retest passed: the read-back and the saved values matched.

Found on voice calls and not fixed yet:

- The agent once said "for example LN-300301" before verification. The likely source is the example in the tool description.
- `verification_status` in the post-call record can be wrong, as above.
- Background Hindi speech once switched the language, and the agent said it had noted a call-back time that nobody gave.
- A birth year spoken as "nineteen ninety" is sometimes misheard. Saying the digits works.

Other limits:

- Bolna says agents must move off GPT-4.1 mini by 31 December 2026. Retest all scenarios after moving.
- "Today" is fixed in the prompt as 23 December 2026, as the case requires.
- A true slow or 5xx API response was not provoked, because the case has no record for it.
- The Bajaj Finance name is used for a class exercise only.
