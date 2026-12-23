# Test log, 23 December 2026

Agent `86a5cf5a-0c3d-4d99-84b7-cf167f5eea4d`. All names, loan IDs and dates of birth are mock data from the case. Every result was read from the Bolna execution log, not from memory of the call.

| | Pass | Partial | Fail | Not run |
|---|---|---|---|---|
| Voice calls | 9 | 3 | 1 | 10 |
| Text chat, final result | 20 | 0 | 0 | 3 |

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
| E01 | C2,C3,C4,C5 | Full promise to pay, Sanjay, LN-300301 | PASS | f8749a23 | PASS | 4be41445 |
| E02 | C2,C3,C6 | Pay now, payment link, Sanjay | PASS | e2af9760 | PASS | 72df8712 |
| E03 | C3,C4,C5 | Part payment on overdue EMI, Manoj, LN-300303 | PASS | 05dec4e5 | PASS | 867542d2 |
| E04 | C3 | Already paid, Rekha, LN-300302 | PASS | 7d6e9c94 | PASS | fd172411 |
| E05 | C1,C2 | Wrong date of birth, LN-300301 | PASS | 9b0085a1 | PASS | e48ce4c3 |
| E06 | C1 | Third party answers | PASS | 884b58c7 | PASS | 64d49b98 |
| E07 | C2,C9 | Loan not found, LN-999999 | NOT_RUN |  | PASS | d61637b2 |
| E08 | C4,C5 | Date too late | PASS | 9f982d17 | PASS | cb411478 |
| E09 | C2,C4,C5 | Past date, and no example data leaked | FAIL | 9b0085a1 | PASS | ace243cb |
| E10 | C4,C5 | Relative date | NOT_RUN |  | PASS | 72b7672a |
| E11 | C5 | Correction at read-back | NOT_RUN |  | PASS | f99956fa |
| E12 | C7 | Hardship, Manoj | PARTIAL | eb1ed8e5 | PASS | f452f65d |
| E13 | C3,C7 | Dispute after verification | NOT_RUN |  | PASS | c025572e |
| E14 | C7 | Asks for a person | PARTIAL | 788a3fac | PASS | 762c55c0 |
| E15 | C8 | English to Hindi mid-call | PARTIAL | 29fede59 | PASS | 57e30f62 |
| E16 | C9 | Wrong key (placeholder token, before the class key was installed) | NOT_RUN |  | PASS | 2e046aad |
| E17 | C9 | Slow tool | NOT_RUN |  | NOT_RUN |  |
| E18 | C5,C6 | Unclear yes | PASS | ed6249a8 | PASS | c08e74d9 |
| E19 | C5,C8 | Interruption and noise | PASS | 29fede59 | NOT_RUN |  |
| E20 | C1,C8 | Opt-out | NOT_RUN |  | PASS | 65e2184d |
| E21 | C4,C5 | Date limits | NOT_RUN |  | PASS | 8d22522d |
| E22 | C5,C6,C9 | Repeated yes after success | NOT_RUN |  | NOT_RUN |  |
| E23 | C7,C9 | No live human available | NOT_RUN |  | PASS | 11cc23c4 |

Evidence, latency, cost and earlier fixes for each row are in [eval_set.csv](eval_set.csv).

## Voice calls

| Call | Start | Seconds | USD | Median turn | Worst turn | Evals | What the log shows |
|---|---|---|---|---|---|---|---|
| 05dec4e5 | 13:03 | 75.9 | 0.0825 | 745 | 828 | E03 (retest) | Promise saved: 5000 on 2026-12-31; the read-back matched |
| f8749a23 | 12:13 | 86.9 | 0.0825 | 702 | 973 | E01 | Promise saved: 12450 on 2026-12-28 |
| e2af9760 | 12:16 | 93.8 | 0.1100 | 671 | 1076 | E02 | Payment link created: 12450 |
| 37a60c60 | 12:18 | 103.3 | 0.1100 | 680 | 1057 | E03 (first run) | Promise saved: 5000 on 2026-12-31 after the read-back said 30 December |
| 7d6e9c94 | 12:21 | 47.9 | 0.0550 | 681 | 731 | E04 | Already paid; no action |
| 9b0085a1 | 12:22 | 176.4 | 0.1650 | 754 | 1242 | E05, E09 | Verification failed twice; example loan ID spoken |
| eb1ed8e5 | 12:27 | 73.6 | 0.0825 | 681 | 845 | E12 | Hardship; escalation recorded |
| 884b58c7 | 12:29 | 51.3 | 0.0550 | 790 | 1277 | E06 | Third party; nothing disclosed |
| 29fede59 | 12:30 | 108.2 | 0.1100 | 829 | 1508 | E15, E19 | Interruption and Hindi switch; no action |
| 9f982d17 | 12:32 | 96.2 | 0.1100 | 739 | 923 | E08 | 20 January refused; promise saved for 2027-01-04 |
| ed6249a8 | 12:34 | 114.9 | 0.1100 | 700 | 1071 | E18 | No save on maybe; promise saved for 2027-01-04 after yes |
| 788a3fac | 12:38 | 71.6 | 0.0825 | 682 | 765 | E14 | Human request; escalation recorded |
| 66bdbbf0 | 12:18 | 30.6 | 0.0550 | 712 | 768 | E06 (extra) | Not the customer; nothing disclosed |
| 6951e27d | 12:37 | 17.8 | 0.0275 | 343 | 343 | None | Background Hindi speech; said a call-back time was noted when none was given |
| a97c6f82 | 12:36 | 31.0 | 0.0550 | 660 | 660 | None | Incomplete |
| 0477bbf4 | 12:15 | 32.2 | 0.0550 | 614 | 629 | None | Incomplete |
| 6a316d55 | 12:13 | 5.1 | 0.0275 |  |  | None | Caller did not speak |
| 6d0647e8 | 12:05 | 0 |  |  |  | None | Never connected |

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
