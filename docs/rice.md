# Feature ideas for ixigo Trains, scored with RICE

## The problem

From [findings.md](findings.md), finding 4: refunds are the largest pain-point theme for ixigo Trains.

- **119 of 982 reviews (12.1%)**, with an average rating of **1.13**. All 119 are negative.
- At least **60** mention a paid add-on or a coupon, and at least **20** of those mention coupons or vouchers.
- About **29** of the others say a refund or a deducted amount has not arrived.

This is what users report in public reviews. We have not seen ixigo's refund records, terms or internal data, so we can't say how often these problems occur or what causes them.

## The three ideas

| | Idea | When it helps | What changes |
|---|---|---|---|
| **A** | **Refund preview** | Before paying for an add-on | Shows what you would get back, and in what form (money or coupon), for each outcome: ticket confirmed, still waitlisted, or cancelled by you. Coupon conditions such as expiry are on the same screen. |
| **B** | **Refund tracker** | After cancelling | Shows each step of a refund with dates, the bank reference number, and what to do if the money hasn't arrived by the expected date. |
| **C** | **Money or coupon choice** | When a refund is due | Where part of a refund would be a coupon, the user can choose a smaller amount in money instead. |

A changes what users **know before paying**, B changes what they can **see afterwards**, and C changes **the refund itself**.

## How RICE works

**Score = Reach × Impact × Confidence ÷ Effort.** A higher score means more expected benefit for the work involved.

- **Reach:** how many people the idea could help. We have no user numbers, so we use **reviews that describe the problem, per 1,000 ixigo Trains reviews**.
- **Impact:** how much it helps each of them. 3 = massive, 2 = high, 1 = medium, 0.5 = low.
- **Confidence:** how sure we are. 100% = high, 80% = medium, 50% = low.
- **Effort:** the work needed, in person-months (one person working for one month).

## Scores

| Idea | Reach | Impact | Confidence | Effort | **RICE score** |
|---|---|---|---|---|---|
| **A. Refund preview** | 61 | 2 | 80% | 2 | **48.8** |
| **B. Refund tracker** | 30 | 1 | 80% | 3 | **8.0** |
| **C. Money or coupon choice** | 20 | 2 | 50% | 4 | **5.0** |

Only the review counts behind Reach come from data. **Every Impact, Confidence and Effort value is an assumption**, and so is using reviews to stand in for users.

## Why each score

### A. Refund preview: 48.8

- **Reach 61 (from data):** 60 of 982 reviews mention a paid add-on or coupon. 60 ÷ 982 × 1,000 = 61.
- **Impact 2, high (assumption):** these users describe a gap between what they expected and what they got. The average rating of 1.13 for refund reviews shows how strongly they feel. A preview addresses that gap before any money is spent. It is not a 3, because it doesn't change the refund itself.
- **Confidence 80% (assumption):** the reviews describe the problem clearly, but we haven't tested whether users would read a preview.
- **Effort 2 person-months (assumption):** mainly one new screen that uses existing add-on rules. It should not need new payment systems.

### B. Refund tracker: 8.0

- **Reach 30 (from data, approximate):** 29 of 982 reviews say the money hasn't arrived. 29 ÷ 982 × 1,000 = 30.
- **Impact 1, medium (assumption):** a tracker reduces uncertainty and calls to support, but it doesn't make the money arrive. In 3 reviews the app already showed the refund as done while the user's bank had not received it, so a status alone would not be enough. This is why the idea includes a bank reference and a next step.
- **Confidence 80% (assumption):** the need is clear in the reviews. We don't know what causes the delays.
- **Effort 3 person-months (assumption):** needs status updates from payment providers and the railway system, as well as new screens.

### C. Money or coupon choice: 5.0

- **Reach 20 (from data):** 20 of 982 reviews mention coupons or vouchers. 20 ÷ 982 × 1,000 = 20.
- **Impact 2, high (assumption):** it directly answers the complaint that a coupon is not the same as money.
- **Confidence 50% (assumption):** it depends on costs and partner agreements that we know nothing about.
- **Effort 4 person-months (assumption):** changes to refund rules, accounting and terms, as well as the app.

## Would different assumptions change the ranking?

| What if… | A | B | C |
|---|---|---|---|
| Scores as above | 48.8 | 8.0 | 5.0 |
| A helps only half as much (Impact 1) | **24.4** | 8.0 | 5.0 |
| A takes twice as long (Effort 4) | **24.4** | 8.0 | 5.0 |
| B reaches as many people as A and has high impact (Reach 61, Impact 2) | 48.8 | **32.5** | 5.0 |

A stays first in every row. B would win only if several assumptions were wrong at once, for example if B were as strong as in the last row **and** A helped only half as much (24.4 against 32.5).

## Decision

**A. Refund preview was chosen** (see the [PRD](PRD.md)). It has the most reviews behind it, needs the least work, and acts before users spend money.

Two things to keep in mind:

- **It could reduce add-on sales,** if some users decide not to buy once they see the conditions. An A/B test should track this.
- **It doesn't help users whose normal refund hasn't arrived.** B is kept as a Phase 2 idea for them.
