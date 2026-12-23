# Latency, cost and business case

**Buyer:** head of customer support, Bajaj Finance. **Job:** remind, verify, and get a dated promise or a payment link.

## Latency

| Measured on 23 Dec 2026 | Samples | Median | Worst |
|---|---|---|---|
| Voice turn, final transcript to first agent audio | 96 | 724 ms | 1,508 ms |
| Language model | 96 | 422 ms | 825 ms |
| Mesa API tool call | 20 | 546 ms | 652 ms |

From 17 connected web calls. p95 for a voice turn is 1,242 ms. The 250 ms endpointing wait and the caller's network come on top.

## Cost measured in testing

| | Value |
|---|---|
| Charged for 17 connected calls | $1.38, or Rs 128 |
| Average per connected call (72 seconds) | Rs 7.50 |
| Calls that ended in a promise, a link or "nothing due" | 7 |
| **All spend divided by those 7 calls** | **Rs 18 per resolved call** |

Test calls include deliberate failures, so this is not a forecast. Converted at [Rs 92.85 per dollar](https://www.x-rates.com/calculator/?from=USD&to=INR&amount=1).

## Planning cost per call

| | Value | Basis |
|---|---|---|
| Bolna Standard rate | Rs 5.52 per minute | [Bolna pricing](https://www.bolna.ai/pricing), all-in |
| Call length | 2 minutes | Estimate, above the 72 seconds measured |
| AI cost per connected call | Rs 11 | 5.52 x 2 |
| Calls closed without a person | 70% | Estimate. The pilot tests this |
| **AI cost per resolved call** | **Rs 16** | 11.04 / 0.70 |
| Human cost per connected call | Rs 55 to 75, midpoint 65 | [Caller Digital](https://www.caller.digital/blog/ai-voice-agent-vs-human-india-cost-roi), outsourced, a vendor's figure |

## At 10,000 connected calls a month

| | Rs per month |
|---|---|
| Today, all human: 10,000 x 65 | 6,50,000 |
| With the agent: 10,000 x 11.04, plus 3,000 calls to a person x 65 | 3,05,400 |
| Gross saving | 3,44,600 |
| Running and review team (estimate) | 1,00,000 |
| **Net saving** | **2,44,600** |
| One-time setup (estimate) | 5,00,000 |
| **Payback** | **about 2 months** |

If only 40% of calls close without a person, net saving falls to about Rs 49,600 a month and payback takes about 10 months. That is why resolution rate decides the pilot.

**Why the volume exists:** 128.85 million customers at 30 September 2026 and 13.45 million new loans in that quarter ([provisional figures, Multibagg](https://www.multibagg.ai/market-pulse/articles/bajaj-finance-aum-q2fy27-update-cmus015pd00282smctcrgpct8)). The number of reminder calls Bajaj Finance makes is not public, so 10,000 is a pilot-size assumption.
