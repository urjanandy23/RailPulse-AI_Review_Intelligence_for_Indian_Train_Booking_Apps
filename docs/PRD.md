# PRD: Refund preview

**Product:** ixigo Trains (independent concept, not affiliated with ixigo) · **Author:** Urjarshi Nandy · **Status:** Draft
**Links:** [Prototype](prototype.html) · [Findings](findings.md) · [RICE scores](rice.md)

> Review numbers come from [findings.md](findings.md), finding 4. They describe what users report in public reviews. We have no internal ixigo data. Anything marked *(A)* is an assumption.

## Problem

Refunds are the largest pain-point theme in ixigo Trains reviews: **119 of 982 (12.1%)**, with an average rating of **1.13**, all negative. They make up **111 of its 344 one-star reviews (32%)**.

At least **60** of the 119 mention a paid add-on or a coupon. Users say they expected money back and got coupons with conditions, or nothing.

## Target users

People about to pay for a refund or travel-plan add-on, mainly because their ticket is waitlisted *(A)*.

## Jobs to be done

- When I'm offered an add-on, I want to know what I'd get back in each case, so I can decide if it's worth the price.
- When my ticket isn't confirmed, I want the refund to match what I was shown, so I don't have to chase support.

## Solution

Before payment, the add-on card shows a **refund preview**:

1. **Three outcomes:** ticket confirmed, ticket still waitlisted, and cancelled by the user.
2. **Amount and form for each:** rupees as money and rupees as coupon, never added into one total.
3. **Coupon conditions** (expiry and where it can be used) on the same screen.
4. **A saved copy** in the booking, shown again when a refund is due.

## Out of scope

Changing refund rules or add-on prices, speeding up refunds, and flights, hotels and buses.

**Phase 2 idea: refund tracker.** The preview doesn't help users whose normal refund is late. About **29** of the other 59 refund reviews say the money hasn't arrived, and in **3** of them the app showed the refund as done but the user says the bank hadn't received it. A tracker would show each step, the bank reference, and what to do next.

## Metrics

| Type | Metric |
|---|---|
| **North star** | Refund-related support contacts per 1,000 users who reach the add-on screen (lower is better) |
| **Adoption** | % of add-on buyers who had the full preview on screen before paying |
| **Guardrails** | Booking completion rate; add-on purchase rate; add-on screen load time and errors |

## Impact estimate (assumption)

If the preview prevented **30%** *(A)* of the 60 add-on and coupon complaints, that would be 18 fewer refund complaints per 982 reviews: from 119 to 101, or from 12.1% to 10.3%. The 30% is a guess to show the scale, not a forecast. The A/B test replaces it with a real number.

## A/B test plan

- **Hypothesis:** showing the preview before payment lowers refund-related support contacts, because users know what to expect.
- **Groups:** 50% see the current screen and 50% see the preview, split at random by user.
- **Primary metric:** % of users with a refund-related support contact within 14 days of the journey date. Count **everyone who reached the add-on screen**, not just buyers, because the preview may change who buys.
- **Guardrails:** stop if booking completion falls by more than 2% *(A)*. Review with the business if add-on purchases fall by more than 10% *(A)*. Some drop may be acceptable if those buyers had misunderstood the add-on.
- **Duration:** 4 weeks of new users *(A)*, then wait until 14 days after the last journey, because refund problems only appear after the trip.
- **Sample size:** baseline 5% *(A)*, smallest change worth detecting 5% → 4% *(A)*, 95% confidence, 80% power: about **6,750 users per group**. Replace the baseline with real data and confirm in Evan Miller's sample size calculator.

## Rollout

| Stage | Who | Move on when |
|---|---|---|
| 1. Internal | Staff | Preview amounts match actual refunds in test bookings |
| 2. Small release | 5% of users, 1 week *(A)* | No errors, and guardrails hold |
| 3. A/B test | 50% / 50% | The primary metric improves and guardrails hold |
| 4. Everyone | 100% | Keep tracking the north star; plan the refund tracker |

The preview can be switched off at any stage without changing bookings.

## Stakeholders

| Team | Role |
|---|---|
| Product | Owns scope, metrics and the launch decision |
| Design | Preview layout, and testing that users understand it |
| Engineering | Builds the preview, the saved copy and the off switch |
| Payments | Confirms refund amounts and timing for each outcome |
| Customer support | Tags refund contacts so they can be measured; answers questions |
| Legal / compliance | Approves the wording of add-on and coupon terms |

## Risks

| Risk | Response |
|---|---|
| Add-on sales fall | Guardrail in the A/B test; agree the limit before starting |
| The preview shows a wrong amount | Use the same rules as the refund system; test before launch |
| Too much text, so users skip it | Three short rows; test understanding with users |
| Reviews don't represent all users | Check against support data and interviews before building |

**Open question:** what should the preview show when only some passengers on a ticket are confirmed?

## User interview insights

*(To be filled in after interviews.)*

| Participant | What they said | What it means for the feature |
|---|---|---|
| | | |
| | | |
| | | |
