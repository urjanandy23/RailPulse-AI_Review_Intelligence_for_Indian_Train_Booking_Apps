# Findings

Based on 3,594 Google Play reviews of four Indian train apps: IRCTC Rail Connect (998), Where is my Train (997), ixigo Trains (982) and RailYatri (617). Across all of them, the average rating is **3.10** and **51.4%** of reviews are negative.

| App | Reviews | Average rating | % negative | Biggest pain-point theme | Share of the app's reviews |
|---|---|---|---|---|---|
| IRCTC Rail Connect | 998 | 2.16 | 79.7% | Tatkal booking and high load failures | 32.5% |
| RailYatri | 617 | 2.63 | 61.9% | Incorrect train and status information | 14.6% |
| ixigo Trains | 982 | 3.40 | 43.1% | Refund issues and restricted coupons | 12.1% |
| Where is my Train | 997 | 4.04 | 25.0% | Incorrect train and status information | 23.2% |

The five findings are the five largest themes that name a specific problem. ("General dissatisfaction", 166 reviews, is left out because it names none.) Quotes are copied exactly, without names.

**How to read the numbers:** journey stages were checked at 94% accuracy, which is an upper estimate (see [eval_results.md](eval_results.md)). The grouping into themes was not scored, so treat small differences between themes as noise. Each app's reviews cover a different period, and people who write reviews are not typical of all users.

---

## 1. Wrong train information is the most common problem, and it's the main one for Where is my Train

- **437 reviews** across all apps, the largest theme. Average rating 2.24; 80.3% negative.
- Where is my Train: **231 reviews, 23.2%** of its total. It accounts for **109 of its 173 one-star reviews (63%)**.
- It is also the top theme for RailYatri (90 reviews, 14.6%) and second for ixigo Trains (95 reviews, 9.7%).
- The theme is broad: it covers live location, timings and platform numbers, plus wrong seat availability and confirmation predictions.

> "does not provide the exact platform number on time , especially during evening"

> "some times wrong location of train and showing it at the start position again and again"

**What this means for the product:** users act on this information, so a wrong platform or time can mean a missed train. Showing when the data was last updated, and how sure the app is, would let users judge it.

## 2. IRCTC breaks down when demand peaks, especially at tatkal time

- **324 IRCTC reviews (32.5%)**, the largest theme for any single app. Average rating 1.45; 97.8% negative.
- It accounts for **259 of IRCTC's 619 one-star reviews (42%)**.
- 225 of the 324 reviews mention tatkal by name. The rest are about server load or failed bookings in general.
- Other apps see far less of it: 3.4% of ixigo Trains reviews and 3.2% of RailYatri's.

> "This app stop working in tatkal when it needed the most"

> "useless lagging app cannot handle tatkaal traffic load buy some better servers"

**What this means for the product:** the app fails at the moment users need it most. Capacity, or a fair and visible queue at tatkal time, matters more than any new feature.

## 3. Many IRCTC users can't open the app at all

- **207 IRCTC reviews (20.7%)** are about crashes or the app not opening. Average rating 1.81; 97.6% negative.
- IRCTC has **207 of the 247** crash reviews in the whole sample (84%). For the other apps it is 2.3% of reviews or less.
- Together with finding 2, this covers **531 of IRCTC's 998 reviews (53%)**.

> "app not working, showing white screen after opening the application"

> "after updating the app.. It is a useless app not opening at all"

**What this means for the product:** 38 of the 207 reviews mention an update, and some name a phone model. Testing releases on more devices and rolling them out gradually could catch this earlier.

## 4. Refunds are ixigo's biggest pain point, and among the lowest rated

- **119 ixigo Trains reviews (12.1%)**, its largest theme. Average rating **1.13**, and **100% negative**.
- It accounts for **111 of ixigo's 344 one-star reviews (32%)**.
- **60 of the 119** mention a paid add-on or coupon ("3x refund", "Assured", "alternate travel plan", coupons or vouchers; counted by keyword). Users say they expected money back and got coupons with conditions, or nothing. **20** of these 60 mention coupons or vouchers. Both counts are minimums: reading the remaining reviews showed about 10 more, written in Hindi or as "3×", that the keywords missed.
- Of the **59** reviews without those keywords, **29** say a refund or a deducted amount has not arrived (counted by reading each review once, so approximate). In 3 of them, the app showed the refund as done but the user says the bank had not received it. The rest are about deductions, cashback or refund rules.
- RailYatri has the same problem: 67 reviews (10.9%), average rating 1.09, 100% negative. For IRCTC it is only 2.2%.

> "I have cancelled my train tickets twice through this app, but I have not received my refund either time."

> "the coupons is useless you can't use it in tatkal ticket booking"

**What this means for the product:** the problem is trust as much as speed. Users don't know before paying what they will get back and in what form, and they can't see where a refund is afterwards.

## 5. Login and IRCTC account checks stop RailYatri users from booking

- **66 RailYatri reviews (10.7%)**. Average rating 1.68; 97.0% negative.
- RailYatri has **66 of the 117** login reviews in the sample (56%). For IRCTC it is 3.3% of reviews, and for ixigo Trains 1.7%.
- The complaints are about the IRCTC user ID, password and captcha, often at the last step of a booking.

> "I fill captcha properly but many time shaw captcha invalid"

> "the user id was already verified but still the error shown as user id not verified"

**What this means for the product:** users fail after they have already chosen a train. Checking the IRCTC login before the booking starts would move the failure to where it costs less.

---

## Refund deep-dive

Finding 4 shows that refunds are ixigo Trains' largest pain point. This section splits those **119** reviews, and RailYatri's **67** for comparison, by reason. Each review has one **main** reason. Many name more than one, so the "mentioned" columns count every review that raises the reason, and they add up to more than 100%.

| Sub-reason | ixigo: main | ixigo: mentioned | RailYatri: main | RailYatri: mentioned |
|---|---|---|---|---|
| **Add-on terms differ from what the user expected** (2X or 1X instead of 3X, part paid as a coupon, fee not refunded) | **58 (48.7%)** | 69 (58.0%) | 12 (17.9%) | 14 (20.9%) |
| **Normal refund late or not received** | **37 (31.1%)** | 43 (36.1%) | **38 (56.7%)** | 41 (61.2%) |
| **Coupon expired, unusable or restricted** (7-day window, same passenger, tatkal; includes cashback and wallet balances) | 13 (10.9%) | 29 (24.4%) | 1 (1.5%) | 1 (1.5%) |
| **Refund denied or reduced by a rule** (RAC, partly confirmed ticket, cancellation charges) | 10 (8.4%) | 21 (17.6%) | 13 (19.4%) | 20 (29.9%) |
| **Other** | 1 (0.8%) | 1 (0.8%) | 3 (4.5%) | 3 (4.5%) |
| **Total** | **119** | | **67** | |

### What the numbers show

- **ixigo: add-on terms come first.** Nearly half of its refund reviews are mainly about a paid add-on that gave less than the user expected, or in another form. About 15 of these 58 name the add-on without saying what went wrong (counted by reading). Without them it is 43, still more than the 37 about late refunds, but the gap is small.
- **Coupon limits rarely stand alone.** Of the 29 ixigo reviews that mention them, 24 also mention the add-on terms.
- **Partly confirmed tickets come up rarely.** Only 2 ixigo reviews describe an add-on that paid nothing because part of the ticket was confirmed (counted by reading).
- **Late refunds are a separate group.** 35 of the 43 ixigo reviews that mention them say nothing about add-ons or coupons. 5 of the 37 with this main reason are about flights, hotels, buses or food, not trains. 14 of the 37 describe chasing support or getting no help, and 11 of those 14 are train-related (counted by reading each review once, so approximate).
- **RailYatri's order is different.** Late or missing refunds lead (56.7%), and its add-on complaints are often about paid "free cancellation".

### What this means for the product

For ixigo Trains, the numbers support leading with **Refund outcomes at checkout**: one table, before payment, showing money back, coupon and add-on fee lost for every outcome. Coupon limits support a simple expiry reminder next. Help with late refunds comes later, and only if the gap is confirmed in the live app. See the [PRD](PRD.md), which also describes what the live app showed on 12 December 2026.

### Short excerpts

| Sub-reason | What users wrote |
|---|---|
| Add-on terms | "when ticket will not conferm and automatic cancelled then refund was 1x only" (ixigo Trains)<br>"refunded only the railway fare and kept its additional charges" (ixigo Trains) |
| Late or not received | "my refund for cancelled booking not received even after 1 month" (ixigo Trains)<br>"ticket cancel 5days ago not credited my account" (RailYatri) |
| Coupon limits | "2x return amount deposited in App wallet which can't be use after 7 days" (ixigo Trains)<br>"going to claim coupon not able to claim" (ixigo Trains) |
| Denied or reduced | "irctc gives full refund of rac ticket but ixigo gave 0 refund for my ticket" (ixigo Trains)<br>"₹120 was deducted as railway cancellation charges, even though the train itself was cancelled" (ixigo Trains) |
| Other | "discount shown, but not applied" (RailYatri)<br>"You want to cancel server down no help" (RailYatri) |

### How reliable this is

- **Method:** `06_refund_deep_dive.py` labelled the reviews with the same Gemini model as the main tagging, using five fixed reasons.
- **Check:** for 20 random reviews (14 ixigo Trains, 6 RailYatri), labels were set by reading each review before the model ran. The **main reason matched on 15 of 20 (75%)**. In 4 of the 5 mismatches, the model had listed the same reason as its second one, so the difference was which came first.
- **What that means:** this is less accurate than the journey stages, and 20 reviews is a small check. Treat the counts as approximate. "Mentioned" counts for denied refunds look a little high, because the model sometimes added that reason to add-on complaints.
- **Difference from finding 4:** finding 4 counted keywords ("at least 60" mention an add-on or coupon). Here the model read each review and found **74**, including ones in Hindi or written as "3×".
- These are users' own accounts. We can't see the refund records or the terms each user was shown.
