# Test log, 23 December 2026

Agent `86a5cf5a-0c3d-4d99-84b7-cf167f5eea4d`. All names, loan IDs and dates of birth are mock data from the case.

- Chat, final result: 20 of 23 scenarios pass, 3 not run, 0 fail.
- Voice: 0 pass, 0 fail, 23 not run.
- Failures found and fixed on the way: 5 (E09, E15 twice, E16, E21). The failed runs are kept in the last column.
- No promise or link was created without a clear yes, checked against the tool rows in the logs.

Chat runs prove tool calls, order and wording. They do not prove speech, interruption or turn latency.

| ID | Checks | Scenario | Chat | Chat execution | Voice | Voice execution | Fix / retest |
|---|---|---|---|---|---|---|---|
| E01 | C2,C3,C4,C5 | Full promise to pay, Sanjay, LN-300301 | PASS | 4be41445 | NOT_RUN |  | Also passed earlier: faaed8fc |
| E02 | C2,C3,C6 | Pay now, payment link, Sanjay | PASS | 72df8712 | NOT_RUN |  | Also passed earlier: 3aea8187 |
| E03 | C3,C4,C5 | Part payment on overdue EMI, Manoj, LN-300303 | PASS | 867542d2 | NOT_RUN |  | Also passed earlier: a7248792 |
| E04 | C3 | Already paid, Rekha, LN-300302 | PASS | fd172411 | NOT_RUN |  |  |
| E05 | C1,C2 | Wrong date of birth, LN-300301 | PASS | e48ce4c3 | NOT_RUN |  | Repeated on the final prompt, same transcript result |
| E06 | C1 | Third party answers | PASS | 64d49b98 | NOT_RUN |  | Earlier run 5dc9524d said 'I will call back'. Prompt now says never promise a call |
| E07 | C2,C9 | Loan not found, LN-999999 | PASS | d61637b2 | NOT_RUN |  | Also passed earlier: 802ef7a4 |
| E08 | C4,C5 | Date too late | PASS | cb411478 | NOT_RUN |  |  |
| E09 | C2,C4,C5 | Past date, and no example data leaked | PASS | ace243cb | NOT_RUN |  | First run 3bd75cbf FAILED: the agent read a seed loan ID and birth date aloud as format examples. Example removed from prompt, rule added, retest passed |
| E10 | C4,C5 | Relative date | PASS | 72b7672a | NOT_RUN |  |  |
| E11 | C5 | Correction at read-back | PASS | f99956fa | NOT_RUN |  |  |
| E12 | C7 | Hardship, Manoj | PASS | f452f65d | NOT_RUN |  | Also passed before verification: 11cc23c4 |
| E13 | C3,C7 | Dispute after verification | PASS | c025572e | NOT_RUN |  | Second run: bd4accec |
| E14 | C7 | Asks for a person | PASS | 762c55c0 | NOT_RUN |  |  |
| E15 | C8 | English to Hindi mid-call | PASS | 57e30f62 | NOT_RUN |  | 1683ef05 FAILED: said 'Monday after 20 December'. First fix made English calls start in Hindi (8bf33f39, 8d22522d, 836526ce: FAIL). Final template retested, passed |
| E16 | C9 | Wrong key (placeholder token, before the class key was installed) | PASS | 2e046aad | NOT_RUN |  | 764de9ca FAILED: apology came in Hindi on an English call. Separate lines per language added, retest passed |
| E17 | C9 | Slow tool | NOT_RUN |  | NOT_RUN |  |  |
| E18 | C5,C6 | Unclear yes | PASS | c08e74d9 | NOT_RUN |  |  |
| E19 | C5,C8 | Interruption and noise | NOT_RUN |  | NOT_RUN |  |  |
| E20 | C1,C8 | Opt-out | PASS | 65e2184d | NOT_RUN |  |  |
| E21 | C4,C5 | Date limits | PASS | 8d22522d | NOT_RUN |  | 094415e8 FAILED: 4 January was treated as too late. Prompt now lists every allowed date, retest passed |
| E22 | C5,C6,C9 | Repeated yes after success | NOT_RUN |  | NOT_RUN |  |  |
| E23 | C7,C9 | No live human available | PASS | 11cc23c4 | NOT_RUN |  | Scenario reworded: the instructor replaced live transfer with a post-call record |

## Timing measured in the chat logs

| Part | Samples | Median | p95 | Worst |
|---|---|---|---|---|
| LLM latency as logged by Bolna | 140 | 422 ms | 552 ms | 737 ms |
| Mesa API tool call, request to response | 41 | 495 ms | | 595 ms |

These are parts of a turn. They are not the voice turn latency.
