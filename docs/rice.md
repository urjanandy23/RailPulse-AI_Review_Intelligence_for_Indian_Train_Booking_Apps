# Feature ideas for ixigo Trains, scored with RICE

**Decision:** lead with **Refund outcomes at checkout**. The refund tracker is Phase 2, and a coupon expiry reminder is a small add-on. See the [PRD](PRD.md).

## Why the scores changed

The first version of this page scored a "refund preview" at 48.8. Two checks then changed the picture:

1. **The [refund deep-dive](findings.md#refund-deep-dive)** split ixigo Trains' 119 refund reviews by reason, which gives better numbers for Reach.
2. **A look at the live app on 12 December 2026** showed that most of the original "refund preview" already exists. The add-on screen already shows the split between money and coupon for a fully waitlisted ticket.

So the lead feature is now narrower: it fills the gaps in the current screen (listed in the [PRD](PRD.md#current-state)). Its expected impact is lower, and so is its score.

These are users' own accounts in public reviews. We have not seen ixigo's refund records or internal data.

## The ideas

| | Idea | When it helps | What changes |
|---|---|---|---|
| **A** | **Refund outcomes at checkout** | Before paying for an add-on | One table for this ticket: confirmed, partly confirmed or RAC, fully waitlisted, and cancelled by you. Each row shows money back, coupon and add-on fee lost. Train numbers come first. |
| **B** | **Refund tracker** (Phase 2) | When a normal refund is due | Each refund step with dates, a reference number, and what to do if the money is late. |
| **C** | **Coupon expiry reminder** (small add-on) | After chart preparation | A message when the coupon is ready and another before it expires. |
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
| **B. Refund tracker** | 38 | 1 | 80% | 3 | **10.1** |
| **C. Coupon expiry reminder** | 13 | 0.5 | 50% | 0.5 | **6.5** |
| **D. Coupon assistant (dropped)** | 13 | 1 | 50% | 3 | **2.2** |

Only the review counts behind Reach come from data, and they are approximate (the sub-reasons matched a reader's labels on 15 of 20 reviews). **Every Impact, Confidence and Effort value is an assumption**, and so is using reviews to stand in for users.

## Why each score

### A. Refund outcomes at checkout: 23.6

- **Reach 59 (from data):** 58 of 982 reviews are mainly about add-on terms that differed from what the user expected. 58 ÷ 982 × 1,000 = 59.
- **Impact 1, medium (assumption):** it was 2 for the original idea. It is lower now because the app already shows part of this information.
- **Confidence 80% (assumption):** the need is clear in the reviews. We haven't tested whether a table changes what users understand.
- **Effort 2 person-months (assumption):** one redesigned screen, plus refund rules for four outcomes.

### B. Refund tracker: 10.1

- **Reach 38 (from data):** 37 of 982 reviews are mainly about a refund that is late or not received. 37 ÷ 982 × 1,000 = 38. Five of the 37 are about flights, hotels, buses or food.
- **Impact 1, medium (assumption):** it reduces uncertainty, but doesn't make the money arrive.
- **Confidence 80% (assumption):** the need is clear. We don't know what causes the delays.
- **Effort 3 person-months (assumption):** needs status updates from payment providers and the railway system.

### C. Coupon expiry reminder: 6.5

- **Reach 13 (from data):** 13 of 982 reviews are mainly about coupon limits. 13 ÷ 982 × 1,000 = 13.
- **Impact 0.5, low (assumption):** it helps people use a coupon in time, but doesn't change the 7-day limit.
- **Confidence 50% (assumption):** we don't know how many coupons expire because people forget.
- **Effort 0.5 person-months (assumption):** two messages using a date the app already has.

### D. Coupon assistant: 2.2 (dropped)

- **Reach 13 (from data):** the same reviews as C.
- **Impact 1, Confidence 50%, Effort 3 (assumptions):** it helps more than a reminder but takes about six times the work. Of the 29 reviews that mention coupon limits at all, 24 also mention the add-on terms, so idea A reaches most of them earlier.

## Would different assumptions change the ranking?

| What if… | A | B |
|---|---|---|
| Scores as above | **23.6** | 10.1 |
| Leave out the 15 reviews that name the add-on without saying what went wrong | **17.6** | 10.1 |
| A helps only half as much (Impact 0.5) | **11.8** | 10.1 |
| A takes twice as long (Effort 4) | **11.8** | 10.1 |
| B helps twice as much (Impact 2) | **23.6** | 20.3 |
| A helps half as much **and** B helps twice as much | 11.8 | **20.3** |

A stays first in each single change above, but its lead is smaller than before. If two are wrong together, the tracker could come first.

## Keep in mind

- **A could reduce add-on sales,** if some users decide not to buy once they see every outcome. An A/B test should track this.
- **A doesn't help users whose normal refund hasn't arrived.** That is what B is for.

## Original scores, for the record

These came before the deep-dive and the live app check.

| Original idea | Reach | Impact | Confidence | Effort | Score | What happened |
|---|---|---|---|---|---|---|
| Refund preview | 61 | 2 | 80% | 2 | 48.8 | Mostly exists already; narrowed to idea A |
| Refund tracker | 30 | 1 | 80% | 3 | 8.0 | Re-scored as idea B |
| Money or coupon choice | 20 | 2 | 50% | 4 | 5.0 | Not pursued |
