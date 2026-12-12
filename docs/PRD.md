# PRD: Refund outcomes at checkout

**Product:** ixigo Trains (independent concept, not affiliated with ixigo) · **Author:** Urjarshi Nandy · **Status:** Draft
**Links:** [Prototype](prototype.html) · [Findings](findings.md) · [RICE scores](rice.md)

> Review numbers come from [findings.md](findings.md) (finding 4 and the refund deep-dive). They describe what users report in public reviews. We have no internal ixigo data. Anything marked *(A)* is an assumption.

## Roadmap

| When | Feature | RICE | Why here |
|---|---|---|---|
| **Now** | Refund outcomes at checkout | 23.6 | Largest group of refund complaints: 58 of 119 |
| **Next** | Coupon expiry reminder | 6.5 | Fewer complaints (13), but very little work |
| **Later, only if validated in the app** | Late refund help | 1.5 | Basic refund status appears to exist already, and we haven't seen the live refund screen |

The order follows the [RICE scores](rice.md). Only Reach comes from data. This PRD covers the **Now** feature in detail.

## Problem

Refunds are the largest pain-point theme in ixigo Trains reviews: **119 of 982 (12.1%)**, with an average rating of **1.13**, all negative.

The largest group, **58 of the 119 (48.7%)**, is mainly about a paid add-on whose terms differed from what the user expected: 1X or 2X instead of 3X, part of it paid as a coupon, or the fee not returned.

## Current state

What the live app showed for a waitlisted ticket. **Checked on one booking on 12 Dec 2026; screens may differ.** Only the add-on screen and its terms pop-up were checked, not the refund screens.

**On the main add-on screen:**
- The headline offers a confirmed ticket or a 3X refund "if your ticket remains fully waitlisted".
- "Max. Refund **₹2,295**", with small print: 3X for flight, 3X for bus, **2X for train**.
- The split: **₹765** to the source account, plus **up to ₹1,530** as a coupon.
- A Yes / No choice, priced at **₹339 per person**.
- A note that the coupon must be claimed and redeemed within **7 days** of chart preparation.

**In the terms pop-up, behind "Read More":**
- The add-on applies only if the **entire ticket** is still waitlisted after chart preparation.
- The fare goes back to the source account. The extra benefit is a coupon, not cash.
- Train: up to 2X (1X to the source account and a 1X train coupon). Bus and flight: 3X or 4X, depending on the plan chosen.
- Once claimed, the coupon's **travel mode can't be changed** or transferred.
- The new journey must also be **completed** within the 7 days.
- The coupon is **single use**, and any unused balance lapses.
- The maximum coupon value is ₹6,000 for 3X and ₹6,500 for 4X.
- The new trip must start and end near the original stations: within 300 km for flights and 100 km for buses.

ixigo's published [Alternate Travel Plan terms](https://www.ixigo.com/trains/alternate-travel) were read separately, on 12 Dec 2026.

So the app already shows how the refund splits between money and coupon. Three gaps remain:

| Gap | Evidence from the deep-dive |
|---|---|
| **The headline shows the best case, not the train case.** For this ticket, rebooking by train gives ₹765 in money and a ₹765 coupon. The ₹2,295 maximum applies to flight or bus. | 58 reviews are mainly about add-on terms that differed from what the user expected |
| **Only the fully waitlisted outcome is on the main screen.** It says the offer applies only if the ticket stays fully waitlisted, but not what happens if it is confirmed, partly confirmed or RAC, or if the user cancels. | 10 reviews are mainly about a refund denied or reduced by a rule. Only 2 describe a partly confirmed ticket with an add-on, so this evidence is thinner |
| **Key coupon limits sit behind "Read More".** The 7-day limit is on the main screen. Single use, the fixed travel mode, the distance limits and the need to finish the new trip in time are not. | 29 reviews mention coupon limits, and 24 of them also mention the add-on terms |

**The add-on fee:** neither the main screen nor the terms pop-up says whether the ₹339 fee is returned. ixigo's published [Alternate Travel Plan terms](https://www.ixigo.com/trains/alternate-travel) do: it is refunded only if IRCTC cancels the train, or if the bus operator cancels a bus booked with the coupon. Some reviewers say theirs wasn't returned, for example "refunded only the railway fare and kept its additional charges".

Some reviews may be older than the current screen, so we can't say that this exact screen led to them.

## Target users

People about to pay for a travel-plan add-on because their ticket is waitlisted *(A)*.

## Jobs to be done

- When I'm offered an add-on, I want to know what I'd get back in each case, so I can decide if it's worth the price.
- When my ticket isn't confirmed, I want the refund to match what I was shown, so I don't have to chase support.

## Solution

An **outcome table for this ticket**, on the add-on screen before payment:

| If the ticket is… | Money back | Coupon | Add-on fee lost (per person) |
|---|---|---|---|
| **Confirmed** | ₹0, you travel | None | ₹339 |
| **Partly confirmed or RAC** | ₹0 if you travel; if you cancel in time, the fare less railway charges | None | ₹339 |
| **Fully waitlisted** | ₹765 | ₹765 for a train | ₹339 |
| **Cancelled by you** | The fare less railway charges | None | ₹339 |

1. **Train numbers come first.** Flight and bus (a coupon of up to ₹1,530) are shown separately, with their distance limits.
2. **Money and coupon are never added into one total.**
3. **Key coupon limits sit next to the coupon:** new trip finished within 7 days, single use, travel mode fixed.
4. **A saved copy** stays in the booking and is shown again when a refund is due.

**Where the table comes from:** the money and coupon in the fully waitlisted row come from the live app. These parts follow ixigo's published [Alternate Travel Plan terms](https://www.ixigo.com/trains/alternate-travel):

- **Partly confirmed or RAC:** not eligible for the add-on's refund, so there is no coupon.
- **Cancelled by you:** not eligible either. IRCTC's cancellation rules decide how much of the fare comes back, so railway charges are not given as an amount.
- **Add-on fee:** refunded only if IRCTC cancels the train, or if the bus operator cancels a bus booked with the coupon. The table covers neither case, so every row shows the fee as lost.

Payments and legal must still confirm every row before any build.

## Next: Coupon expiry reminder

One message when the coupon is ready after chart preparation, and one 2 days before it expires *(A)*. Coupon limits are the main reason in 13 reviews, which supports a reminder but not a larger assistant.

## Later (validate first): Late refund help

The outcome table doesn't help users whose normal refund is late. **37 of the 119 reviews (31.1%)** are mainly about this. 14 of those 37 describe chasing support or getting no help, and **11 of the 14 are train-related** (counted by reading, so approximate).

**What appears to exist already** *(still to be confirmed in the app; we have not seen the refund screen)*:

- **Refund status:** ixigo's [support page](https://www.ixigo.com/support) explains how to check it from a booking in My Trips.
- **Expected date:** for transfers from an ixigo money max balance, the [ixigo money page](https://www.ixigo.com/money) says the status and expected date are sent by email, SMS and WhatsApp.
- **Reference number:** one reviewer saw a UTR (bank reference) number for the refund, but said it was the same as the one for the payment.

(Both pages read on 12 Dec 2026.)

**The gap is what happens once a refund is late.** In 3 ixigo reviews, the app showed the refund as done but the user says the bank had not received it. Two of them say ixigo sent them to the bank and the bank didn't have the money either.

So this is an improvement to the existing status, with two parts:

1. **The right reference number.** Show the refund's own number, clearly separate from the payment's UTR.
2. **One-tap escalation.** Once the expected date passes, the user can raise a case. ixigo follows up with the bank, and the user sees the case status: raised, bank contacted, bank replied.

It doesn't make the bank pay faster. It moves the chasing from the user to ixigo.

**Confirm in the app before building:**

- Is there already a next step on the refund screen once a refund is late?
- Is a reference number always shown, and is it the refund's own?
- Is an expected date shown for every refund? The escalation depends on it.
- Does support already follow up with banks? If so, the work is mainly to make that visible.

It scores lowest on [RICE](rice.md) (1.5). If the live screen already covers these points, drop it.

## Out of scope

Changing refund rules, coupon rules or add-on prices; speeding up refunds; a guided post-chart coupon assistant; refunds for flights, hotels and buses.

## Metrics

| Type | Metric |
|---|---|
| **North star** | Refund-related support contacts per 1,000 users who reach the add-on screen (lower is better) |
| **Adoption** | % of add-on buyers who had all four outcomes on screen before paying |
| **Reminder** | % of issued coupons used before they expire |
| **Guardrails** | Booking completion rate; add-on purchase rate; add-on screen load time and errors |

## Impact estimate (assumption)

If the table prevented **20%** *(A)* of the 58 complaints about add-on terms, that would be about 12 fewer refund complaints per 982 reviews: from 119 to 107, or from 12.1% to 10.9%. The 20% is a guess to show the scale, not a forecast. It is lower than the 30% in the first draft because the app already shows part of this information.

## A/B test plan

- **Hypothesis:** showing all four outcomes before payment lowers refund-related support contacts, because users know what to expect.
- **Groups:** 50% see the current screen and 50% see the outcome table, split at random by user.
- **Primary metric:** % of users with a refund-related support contact within 14 days of the journey date. Count **everyone who reached the add-on screen**, not just buyers, because the table may change who buys.
- **Guardrails:** stop if booking completion falls by more than 2% *(A)*. Review with the business if add-on purchases fall by more than 10% *(A)*. Some drop may be acceptable if those buyers had expected something different.
- **Duration:** 4 weeks of new users *(A)*, then wait until 14 days after the last journey, because refund problems only appear after the trip.
- **Sample size:** baseline 5% *(A)*, smallest change worth detecting 5% → 4% *(A)*, 95% confidence, 80% power: about **6,750 users per group**. Replace the baseline with real data and confirm in Evan Miller's sample size calculator.
- **Reminder:** test it separately, so its effect isn't mixed with the table's.

## Rollout

| Stage | Who | Move on when |
|---|---|---|
| 1. Internal | Staff | Amounts in the table match actual refunds in test bookings |
| 2. Small release | 5% of users, 1 week *(A)* | No errors, and guardrails hold |
| 3. A/B test | 50% / 50% | The primary metric improves and guardrails hold |
| 4. Everyone | 100% | Keep tracking the north star; start the coupon expiry reminder |

The table can be switched off at any stage without changing bookings.

## Stakeholders

| Team | Role |
|---|---|
| Product | Owns scope, metrics and the launch decision |
| Design | Table layout, and testing that users understand it |
| Engineering | Builds the table, the saved copy, the reminder and the off switch |
| Payments | Confirms refund amounts and timing for each outcome |
| Customer support | Tags refund contacts so they can be measured; answers questions |
| Legal / compliance | Approves the wording of add-on and coupon terms |

## Risks

| Risk | Response |
|---|---|
| Add-on sales fall | Guardrail in the A/B test; agree the limit before starting |
| The table shows a wrong amount | Use the same rules as the refund system; test before launch |
| Too much to read, so users skip it | Four short rows, with details only for the row tapped; test with users |
| The current screen is already enough | Test understanding of the current screen first, before building |
| Reviews don't represent all users | Check against support data and interviews before building |

**Open question:** for a partly confirmed ticket, what exactly does each passenger get back, and by when must they cancel?

## Planned validation

**No interviews have been done yet.** Before building, talk to **5 people** who were offered the add-on for a waitlisted ticket: a mix of some who bought it and some who skipped it. About 20 minutes each.

**What we want to learn:** do people understand what they would get back, and does the outcome table explain it better than the current screen?

1. Ask what they remember about the add-on, and why they bought or skipped it.
2. Show the "Before" and "After" screens from the [prototype](prototype.html). Change which one comes first from person to person, because the first screen can teach the answers to the second.
3. For each screen, ask them to answer in their own words, without help:

| Question | Right answer |
|---|---|
| If the ticket stays fully waitlisted and you rebook by train, what do you get? | ₹765 in money and a ₹765 coupon |
| What do you get back if the ticket is confirmed, or only partly confirmed? | No money back if you travel, and no coupon |
| What are the limits on the coupon? | Finish the new trip within 7 days, single use, travel mode fixed |

4. Ask whether they would buy the add-on after seeing each screen.
5. If they have had a late refund, ask what the app showed and what they did next. This helps decide on Late refund help.

**What we would do with the results** *(cut-offs are assumptions)*:

| If we see… | Then… |
|---|---|
| At least 4 of 5 understand the table, and fewer understand the current screen | Go ahead to the A/B test |
| At least 4 of 5 already understand the current screen | This disagrees with the reviews, which may be about an older screen. Don't build the full table. Check recent reviews and support contacts first |
| People misread the table too | Redesign it and test with 5 more people |
| People understand the terms but still find them unfair | A clearer screen won't fix that. Take the coupon rules to the business as a separate question |
| People mostly raise another refund problem, such as late refunds | Check support data, then re-score the roadmap |

Five interviews can show where people get confused, but not how common it is. If they disagree with the 119 reviews, neither side wins by default: support data decides. Notes will be kept without names or booking details.
