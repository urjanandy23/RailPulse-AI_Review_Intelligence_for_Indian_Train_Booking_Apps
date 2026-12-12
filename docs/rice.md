# Feature ideas for ixigo Trains, scored with RICE

**Decision:** the roadmap follows the scores. See the [PRD](PRD.md).

- **Now:** Refund outcomes at checkout
- **Next:** Coupon expiry reminder
- **Later, only if validated in the app:** Late refund help

## Why the scores changed

The first version of this page scored a "refund preview" at 48.8. Two checks then changed the picture:

1. **The [refund deep-dive](findings.md#refund-deep-dive)** split ixigo Trains' 119 refund reviews by reason, which gives better numbers for Reach.
2. **A look at the live app on 12 December 2026** showed that most of the original "refund preview" already exists. The add-on screen already shows the split between money and coupon for a fully waitlisted ticket.

So the lead feature is now narrower: it fills the gaps in the current screen (listed in the [PRD](PRD.md#current-state)). Its expected impact is lower, and so is its score.

The refund tracker was then narrowed too. ixigo's public pages and a few reviews suggest that a basic refund status, a reference number and expected-date messages already exist (details in the [PRD](PRD.md#later-validate-first-late-refund-help)). So the tracker, scored at 10.1, became **Late refund help**, which covers only what happens once a refund is late.

These are users' own accounts in public reviews. We have not seen ixigo's refund records or internal data.

## The ideas

| | Idea | When it helps | What changes |
|---|---|---|---|
| **A** | **Refund outcomes at checkout** | Before paying for an add-on | One table for this ticket: confirmed, partly confirmed or RAC, fully waitlisted, and cancelled by you. Each row shows money back, coupon and add-on fee lost. Train numbers come first. |
| **B** | **Coupon expiry reminder** (next) | After chart preparation | A message when the coupon is ready and another before it expires. |
| **C** | **Late refund help** (later, validate first) | When a normal refund is late | The refund's own reference number, not the payment's. Once the expected date passes, one tap raises a case: ixigo follows up with the bank and the user sees the case status. |
| **D** | **Post-chart coupon assistant** (dropped) | After chart preparation | A guided flow to claim the coupon and find a new trip. |

## How RICE works

**Score = Reach × Impact × Confidence ÷ Effort.** A higher score means more expected benefit for the work involved.

- **Reach:** how many people the idea could help. We have no user numbers, so we use **reviews whose main reason is this problem, per 1,000 ixigo Trains reviews**.
- **Impact:** how much it helps each of them. 3 = massive, 2 = high, 1 = medium, 0.5 = low.
- **Confidence:** how sure we are. 100% = high, 80% = medium, 50% = low.
- **Effort:** the work needed, in person-months (one person working for one month).

## Scores

| Idea | Reach | Impact | Confidence | Effort | **RICE score** |
|---|---|---|---|---|---|
| **A. Refund outcomes at checkout** | 59 | 1 | 80% | 2 | **23.6** |
| **B. Coupon expiry reminder** | 13 | 0.5 | 50% | 0.5 | **6.5** |
| **C. Late refund help** | 11 | 0.5 | 80% | 3 | **1.5** |
| **D. Coupon assistant (dropped)** | 13 | 1 | 50% | 3 | **2.2** |

**Late refund help scores lowest, so it comes last.** It stays on the roadmap because it is the only idea here for users whose refund is late. It should go ahead only if a look at the live refund screen confirms the gap. D scores slightly higher but is dropped, because A and B cover most of what it would do.

Only the review counts behind Reach come from data, and they are approximate (the sub-reasons matched a reader's labels on 15 of 20 reviews). **Every Impact, Confidence and Effort value is an assumption**, and so is using reviews to stand in for users.

## Why each score

### A. Refund outcomes at checkout: 23.6

- **Reach 59 (from data):** 58 of 982 reviews are mainly about add-on terms that differed from what the user expected. 58 ÷ 982 × 1,000 = 59.
- **Impact 1, medium (assumption):** it was 2 for the original idea. It is lower now because the app already shows part of this information.
- **Confidence 80% (assumption):** the need is clear in the reviews. We haven't tested whether a table changes what users understand.
- **Effort 2 person-months (assumption):** one redesigned screen, plus refund rules for four outcomes.

### B. Coupon expiry reminder: 6.5

- **Reach 13 (from data):** 13 of 982 reviews are mainly about coupon limits. 13 ÷ 982 × 1,000 = 13. One of the 13 is about metro cashback. Without it the score would be 6.0 and the order would not change.
- **Impact 0.5, low (assumption):** it helps people use a coupon in time, but doesn't change the 7-day limit.
- **Confidence 50% (assumption):** we don't know how many coupons expire because people forget.
- **Effort 0.5 person-months (assumption):** two messages using a date the app already has.

### C. Late refund help: 1.5 (was 10.1 as a refund tracker)

| | Before | Now | Why |
|---|---|---|---|
| **Reach** (from data) | 38 | **11** | 37 of 982 reviews are mainly about a late or missing refund. 14 of them describe chasing support or getting no help (counted by reading each review once, so approximate). 3 of those 14 are about flights or food orders, which leaves 11. 11 ÷ 982 × 1,000 = 11. |
| **Impact** (assumption) | 1, medium | **0.5, low** | Status, a reference number and expected-date messages appear to exist, so the feature adds less. It saves users from chasing, but the bank still decides when the money arrives. |
| **Confidence** (assumption) | 80% | 80%, unchanged | The 11 reviews are clear about the problem. We haven't seen the live refund screen, so 50% is also tested below. |
| **Effort** (assumption) | 3 | 3, unchanged | There is less to build on the status screen, but raising cases and following up with banks is new work for support and payments. |

- It scored 1.9 for a short time, with Reach 14. Leaving out the 3 flight and food reviews brought it to 1.5.
- Some of the 11 don't say what was booked. They are counted as train-related because this is a train app.
- Reach is probably on the low side. Many of the other late-refund reviews are short and don't say whether the user asked for help.
- Only one review says the refund showed the same UTR (bank reference) number as the payment, so that part rests on very little evidence.

### D. Coupon assistant: 2.2 (dropped)

- **Reach 13 (from data):** the same reviews as B.
- **Impact 1, Confidence 50%, Effort 3 (assumptions):** it helps more than a reminder but takes about six times the work. Of the 29 reviews that mention coupon limits at all, 24 also mention the add-on terms, so idea A reaches most of them earlier.

## Would different assumptions change the ranking?

| What if… | A | B | C |
|---|---|---|---|
| Scores as above | **23.6** | 6.5 | 1.5 |
| Leave out the 15 reviews that name the add-on without saying what went wrong | **17.6** | 6.5 | 1.5 |
| A helps only half as much (Impact 0.5) | **11.8** | 6.5 | 1.5 |
| A takes twice as long (Effort 4) | **11.8** | 6.5 | 1.5 |
| B takes twice as long (Effort 1) | **23.6** | 3.3 | 1.5 |
| C reaches all 32 train-related late-refund reviews (Reach 33) | **23.6** | 6.5 | 4.4 |
| C helps twice as much (Impact 1) | **23.6** | 6.5 | 2.9 |
| We are less sure about C (Confidence 50%) | **23.6** | 6.5 | 0.9 |
| A helps half as much **and** C reaches all 32 **and** C helps twice as much | **11.8** | 6.5 | 8.8 |

A stays first in every case tested. C passes B only when its Reach and Impact are both higher than we think.

## Keep in mind

- **A could reduce add-on sales,** if some users decide not to buy once they see every outcome. An A/B test should track this.
- **A doesn't help users whose normal refund hasn't arrived.** That is what C is for.

## Original scores, for the record

These came before the deep-dive and the live app check.

| Original idea | Reach | Impact | Confidence | Effort | Score | What happened |
|---|---|---|---|---|---|---|
| Refund preview | 61 | 2 | 80% | 2 | 48.8 | Mostly exists already; narrowed to idea A |
| Refund tracker | 30 | 1 | 80% | 3 | 8.0 | Re-scored at 10.1 after the deep-dive, then narrowed to idea C |
| Money or coupon choice | 20 | 2 | 50% | 4 | 5.0 | Not pursued |
