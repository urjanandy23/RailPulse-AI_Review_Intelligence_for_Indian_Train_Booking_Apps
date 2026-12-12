# RailPulse: AI Review Intelligence for Indian Train-Booking Apps

Finds the biggest pain points in Indian train apps from real Google Play reviews, and turns the top one into a product proposal.

**By Urjarshi Nandy**

## At a glance

| | |
|---|---|
| **Reviews fetched** | 24,000 (6,000 for each of 4 apps) |
| **Reviews tagged by AI** | 3,594, sampled evenly by week |
| **Tagging accuracy** | 92–94% against a human-adjudicated reference set of 100 reviews (94% overall, 92% without pure-praise reviews) |
| **Output** | Power BI dashboard, 5 findings, a feature PRD and a prototype |

Accuracy was measured with **model-assisted labelling with human adjudication**: a second model labelled the same 100 reviews, and a human settled all 14 disagreements. It is an upper estimate, because mistakes that both models made are not caught. [How it was measured](docs/eval_results.md)

**Top pain point per app**

| App | Reviews | Avg rating | Top pain point | Share of its reviews |
|---|---|---|---|---|
| IRCTC Rail Connect | 998 | 2.16 | Tatkal booking and high-load failures | 32.5% |
| Where is my Train | 997 | 4.04 | Incorrect train and status information | 23.2% |
| RailYatri | 617 | 2.63 | Incorrect train and status information | 14.6% |
| ixigo Trains | 982 | 3.40 | Refund issues and restricted coupons | 12.1% |

**Read more:** [Findings](docs/findings.md) · [PRD](docs/PRD.md) · [PRD (PDF)](docs/RailPulse_PRD.pdf) · [Live prototype](https://urjanandy23.github.io/RailPulse-AI_Review_Intelligence_for_Indian_Train_Booking_Apps/prototype.html) · [Accuracy results](docs/eval_results.md) · [Full explanation](docs/EXPLAINED.md)

**On this page:** [How it works](#how-it-works) · [Key findings](#key-findings) · [Dashboard](#dashboard) · [Method](#method-in-detail) · [Product process](#product-process) · [Decisions](#key-decisions-and-trade-offs) · [What I learned](#what-i-learned) · [Repository](#repository-structure) · [Run it](#run-it-yourself)

## The problem

Train apps get thousands of reviews, many of them short, informal and in Hinglish. Star ratings show that users are unhappy, but not why. RailPulse reads the reviews, labels what each one is about, and counts the problems.

## How it works

```mermaid
flowchart TB
    subgraph data["Get the data"]
        direction LR
        A["Google Play Store"] --> B["Collect and clean"] --> C["Sample by week"]
    end
    subgraph analysis["Find the problems"]
        direction LR
        D["LLM tagging"] --> E["Accuracy check"] --> F["Analysis and themes"] --> G["Power BI dashboard"]
    end
    subgraph product["Choose what to build"]
        direction LR
        H["Refund deep-dive"] --> I["Live-app check"] --> J["RICE scoring"] --> K["PRD and prototype"]
    end
    data --> analysis --> product
```

**1. Google Play Store.** The reviews come from the public store pages of four Indian train apps. Reviews are free to read and describe problems in users' own words. Star ratings alone show that people are unhappy, but not why.

**2. Collect and clean.** A script downloads the 6,000 newest reviews for each app, 24,000 in total. It then removes repeated texts and reviews under 5 words, because "good" or "worst app" doesn't say what went right or wrong. That leaves 7,331 reviews.

**3. Sample by week.** Up to 1,000 reviews per app are picked, and each week keeps its share. This way, one bad week, such as an outage, can't look bigger than it was. The result is 3,594 reviews.

**4. LLM tagging.** A large language model reads every review and returns three labels: the journey stage, the sentiment and the main problem in a few words. An LLM is used because many reviews are misspelled or in Hinglish, which simple keyword rules miss.

**5. Accuracy check.** A second model labels 100 of the same reviews without seeing the first model's answers. A human settles every disagreement. Every finding is a count of AI labels, so it matters how often those labels are right.

**6. Analysis and themes.** The model described each problem in its own words, so the same complaint appears in many versions. These are grouped into 15 themes, and then counted for each app.

**7. Power BI dashboard.** Four pages show ratings, pain points and negative reviews by app. Percentages are used instead of raw counts, because the apps have different numbers of reviews.

**8. Refund deep-dive.** Refunds were the largest pain point for ixigo Trains, but "refunds" covers several different problems. The 119 reviews are split by main reason, so that the proposal answers a specific problem and not a broad topic.

**9. Live-app check.** The add-on screen in the live app was checked on one booking, on 12 December 2026. Reviews say what people complain about, but not what the app already does. This step changed the proposal.

**10. RICE scoring.** Each idea is scored on Reach, Impact, Confidence and Effort. Reach comes from the review counts, and the other three are assumptions. The scores set the order of the roadmap.

**11. PRD and prototype.** The PRD covers the problem, the solution, the metrics, an A/B test and a staged rollout. The prototype lets people try the idea before anyone builds it.

## Key findings

1. **Wrong train information** is the most common problem: 437 reviews across all apps, and 63% of Where is my Train's 1-star reviews.
2. **IRCTC struggles at peak load:** 324 of its 998 reviews (32.5%) are about tatkal booking or high load.
3. **Many IRCTC users can't open the app:** 207 reviews (20.7%) report crashes or launch errors.
4. **Refunds are ixigo's largest pain point:** 119 reviews (12.1%), with an average rating of 1.13. Nearly half (58) are mainly about add-on terms that differed from what the user expected, and 37 about late or missing refunds.
5. **Login problems stop RailYatri users:** 66 reviews (10.7%), often at the last step of booking.

## Dashboard

**Overview**
![Overview page with average rating, review count and share of negative reviews](docs/dashboard_overview.jpeg)

**Pain points**
![Pain points for ixigo Trains, with refund issues as the largest theme](docs/dashboard_pain_points.jpeg)

**Share of negative reviews by journey stage**
![Heatmap of negative reviews by journey stage and app](docs/dashboard_heatmap.jpeg)

**Ratings and sentiment by app**
![Star ratings, negative share and top 1-star complaints by app](docs/dashboard_ratings.jpeg)

To build it yourself, follow the [dashboard guide](powerbi/DASHBOARD_GUIDE.md).

## Method in detail

This is a summary. [EXPLAINED.md](docs/EXPLAINED.md) has the full version, with every check.

### Data

**Apps.** IRCTC Rail Connect, ixigo Trains, RailYatri and Where is my Train. All four are mainly about trains, so they can be compared. The first list had MakeMyTrip, but in a trial run only 24 of its 515 cleaned reviews (5%) mentioned trains. RailYatri replaced it.

**Collection.** The 6,000 newest reviews for each app, in English, from India. Only the app, review ID, rating, text, date, thumbs-up count and app version are kept. Reviewer names and photos are never stored.

**Cleaning.** Counts are for all four apps together.

| Step | Removed | Reviews left |
|---|---|---|
| Fetched | | 24,000 |
| Drop empty reviews | 0 | 24,000 |
| Drop repeated texts within an app ("good" appeared 3,430 times) | 10,991 | 13,009 |
| Drop reviews under 5 words | 5,678 | 7,331 |

**Sampling.** Each app is capped at 1,000 reviews, and each week keeps the same share it had in the cleaned data. This is called stratified sampling. A fixed random seed (42) means the same input always gives the same sample.

| App | Cleaned | Tagged | Period covered |
|---|---|---|---|
| IRCTC Rail Connect | 2,514 | 998 | 12 Nov – 10 Dec 2026 |
| Where is my Train | 2,044 | 997 | 3 Nov – 10 Dec 2026 |
| ixigo Trains | 982 | 982 | 26 Sep – 10 Dec 2026 |
| RailYatri | 1,791 | 617 | 1 Jan – 10 Dec 2026 |

**Why RailYatri is limited to 2026.** It gets far fewer reviews, so its 6,000 newest go back to March 2025. Using them all would compare older problems, some perhaps already fixed, with the other apps' last few weeks. Keeping only 2026 leaves 617 reviews.

More: [EXPLAINED.md, section 2](docs/EXPLAINED.md#2-data-collection-and-cleaning)

### Tagging

Gemini (`gemini-3.5-flash-lite`) gives each review three labels:

- **Journey stage:** exactly one of 10 stages, listed below.
- **Sentiment:** positive, neutral or negative, from the text alone. The model never sees the star rating.
- **Pain point:** the main problem in 3–6 words, or "none".

| Journey stage | What it covers |
|---|---|
| `search_and_discovery` | Finding trains, seats and fares |
| `booking_and_payment` | Booking, tatkal, payments and fees |
| `waitlist_and_confirmation` | Waitlist, RAC, PNR status and predictions |
| `cancellation_and_refund` | Cancelling, refunds and charges |
| `live_train_status` | Train location, delays and platforms |
| `app_performance_and_bugs` | Crashes, slowness, login and OTP |
| `customer_support` | No reply or unhelpful support |
| `ads_and_upselling` | Ads, pop-ups and paid add-ons |
| `praise_only` | Praise with no complaint at all |
| `other` | Off-topic or unclear |

**How the requests work**

- **Batches:** 20 reviews go in each request. This shares the cost of the long prompt and needs 20 times fewer requests.
- **JSON output:** the answer is structured data, and the script checks every label against the allowed list.
- **Cache:** tags are saved after every batch, so a crash loses one batch at most. The first run did crash, after 460 reviews, and nothing was lost.
- **Retries:** if the service is busy or the per-minute limit is reached, the script waits 10 seconds, then 20, then 40, and tries again. Missing or invalid answers get another pass.

**Improving the prompt.** The [prompt](tagging_prompt.txt) was first tested on 20 reviews. "good app very expensive…" came back as pure praise, so the rule was tightened: any complaint or request, even a small one, overrides praise. That review was added as an example. A second review that was *not* added to the prompt was corrected too, which suggests the rule itself works.

More: [EXPLAINED.md, section 3](docs/EXPLAINED.md#3-llm-tagging)

### Accuracy

The method is **model-assisted labelling with human adjudication**:

1. 100 tagged reviews were picked at random, 25 per app.
2. A second, larger model from a different company labelled them without seeing Gemini's answers.
3. The two models agreed on 86. Those labels were accepted as correct.
4. A human settled the other 14, without knowing which model had given which label.

| Measure | Result |
|---|---|
| Accuracy on all 100 reviews | **94%** |
| Accuracy without pure-praise reviews | **92%** (48 of 52) |

**Why it is an upper estimate.** Nobody checked the 86 agreed reviews by hand. If both models made the same mistake, it counts as correct, so the score could not have come out below 86%. The sample is also small: the 95% confidence interval is about 88% to 97%.

More: [accuracy results](docs/eval_results.md), with the confusion matrix and example errors

### Analysis

**Themes.** 2,066 reviews contain a complaint, described in 1,721 different ways. "unable to book tatkal tickets" and "tatkal booking fails" are the same problem, for example. The whole list was sent to the model in one call, which grouped it into **15 themes**. The result is saved and reused, so the counts stay the same on every run.

**Metrics.** The dashboard uses these four:

| Metric | How it is calculated |
|---|---|
| Reviews | Number of reviews in the group |
| Average rating | Sum of star ratings ÷ number of reviews |
| % negative | Reviews with negative sentiment ÷ all reviews in the group |
| % of app's reviews | Reviews in the group ÷ **all** of that app's reviews |

For example, ixigo Trains has 119 refund reviews out of 982, which is 12.1%.

More: [EXPLAINED.md, section 5](docs/EXPLAINED.md#5-analysis) and the [dashboard guide](powerbi/DASHBOARD_GUIDE.md)

## Product process

The proposal is for ixigo Trains, where refunds are the largest pain point.

### 1. Split the problem

The [refund deep-dive](docs/findings.md#refund-deep-dive) gives each refund review one main reason. RailYatri is included for comparison.

| Main reason | ixigo Trains | RailYatri |
|---|---|---|
| **Add-on terms differed from what the user expected** | **58 (48.7%)** | 12 (17.9%) |
| **Refund late or not received** | 37 (31.1%) | **38 (56.7%)** |
| Coupon expired, unusable or restricted | 13 (10.9%) | 1 (1.5%) |
| Refund denied or reduced by a rule | 10 (8.4%) | 13 (19.4%) |
| Other | 1 (0.8%) | 3 (4.5%) |
| **Total** | **119** | **67** |

These counts are approximate. On a check of 20 reviews, the main reason matched a reader's label on 15.

### 2. Check the live app

On 12 December 2026 I checked the add-on screen on one booking. It already shows how a refund splits between money and a coupon for a fully waitlisted ticket. Three gaps were left:

1. **The headline shows the best case, not the train case.** The ₹2,295 maximum is for a flight or bus. Rebooking by train gives ₹765 in money and a ₹765 coupon.
2. **Only one outcome is explained.** The main screen doesn't say what happens if the ticket is confirmed, partly confirmed or cancelled.
3. **Key coupon limits sit behind "Read More".** The 7-day limit is shown, but not that the coupon is single use or that its travel mode is fixed.

Other bookings may show something different.

### 3. Re-score the idea

The first idea was a "refund preview", which scored **48.8**. The live check showed that most of it already existed. The idea was narrowed to the three gaps, its Impact was cut from 2 to 1, and Reach moved from 61 to 59 with the deep-dive counts. The new score is **23.6**. It is lower, but more honest.

### 4. Let the scores set the roadmap

| Roadmap | Feature | Reach | Impact | Confidence | Effort | RICE |
|---|---|---|---|---|---|---|
| **Now** | Refund outcomes at checkout | 59 | 1 | 80% | 2 | **23.6** |
| **Next** | Coupon expiry reminder | 13 | 0.5 | 50% | 0.5 | **6.5** |
| **Later, only if validated in the app** | Late refund help | 11 | 0.5 | 80% | 3 | **1.5** |
| **Dropped** | Coupon assistant | 13 | 1 | 50% | 3 | **2.2** |

Only Reach comes from data: reviews mainly about the problem, per 1,000 ixigo Trains reviews. The other inputs are assumptions, explained in [rice.md](docs/rice.md). The lead feature stays first in every case tested there. The coupon assistant was dropped because the first two ideas cover most of what it would do.

**The lead feature** is one table, shown before payment. It lists the money back, the coupon and the add-on fee lost if the ticket is confirmed, partly confirmed or RAC, fully waitlisted, or cancelled.

**[Try the live prototype](https://urjanandy23.github.io/RailPulse-AI_Review_Intelligence_for_Indian_Train_Booking_Apps/prototype.html)** to compare before and after, or read the [PRD](docs/PRD.md).

### 5. Plan the validation

Nothing has been tested with users yet. The [plan](docs/PRD.md#planned-validation) has two steps:

- **5 short interviews** with people who bought or skipped the add-on, to see whether they understand the table better than the current screen. The PRD says what to do if the answers disagree with the reviews.
- **An A/B test** that compares how many people contact support about a refund within 14 days of their journey. It needs about 6,750 users per group to detect a drop from 5% to 4%. Both percentages are assumptions.

This is an independent concept based on public reviews. It is not affiliated with any of the apps.

## Key decisions and trade-offs

| Decision | Why | Alternative considered |
|---|---|---|
| **Replace MakeMyTrip with RailYatri** | Only 5% of MakeMyTrip's reviews were about trains, so it would have blurred the comparison | Keep MakeMyTrip, as first planned |
| **Tag up to 1,000 reviews per app** | Groq, the first LLM service used, allows 200,000 free tokens a day. The first sample, 1,500 per app, would have taken about 2.6 days | Tag everything, or pay for a higher limit |
| **Switch from Groq to Gemini** | Groq's daily limit stopped the run after 1,779 reviews. Gemini tagged all 3,594 in about 10 minutes, for free | Wait for the limit to reset, or pay |
| **Never mix the two models** | They agreed on the journey stage for only 80.7% of 1,281 reviews. Mixing them could make a difference between models look like a difference between apps. The cost was redoing finished work | Keep Groq's tags and let Gemini do the rest |
| **Drop the weekly trend** | All four apps share only 3 full weeks, and RailYatri has 8–13 reviews in each. That is too little to call a trend | A weekly or monthly trend, as first planned |
| **Keep review text local** | It protects the people who wrote the reviews. The dashboard files have no text or review IDs. The cost is that others can't re-create the exact numbers | Publish the full dataset |
| **Narrow the feature after checking the live app** | Most of the first idea already existed, so proposing it again would have added little | Build the original refund preview |

More: [EXPLAINED.md, section 7](docs/EXPLAINED.md#7-design-decisions)

## What I learned

- **Check the live product before proposing a feature.** My first idea mostly existed already. Looking at one screen cut its score by half, and I should have looked before scoring it.
- **Validate the AI instead of trusting it.** Two capable models disagreed on about 1 in 5 reviews. Settling the disagreements also showed a gap that no score would reveal: my categories had no place for feature requests.
- **Let the data choose the solution.** "Fix refunds" sounded like one problem. Splitting 119 reviews showed that unexpected add-on terms and late money are separate problems that need different answers.
- **Check the limits before planning the work.** I found the daily token limit by hitting it, and that changed both the sample size and the model.
- **Reviews are a starting point, not proof.** They show what people complain about, not how common it is or what they expected. That is why the next step is talking to users.

## Repository structure

```text
├── 01_collect.py              Downloads, cleans and samples the reviews
├── 02_tag.py                  Tags each review with Gemini
├── 03_make_eval_sheet.py      Picks 100 reviews for the accuracy check
├── 04_score_eval.py           Runs the second model and scores the result
├── 05_analyse.py              Groups pain points into themes, writes the CSVs
├── 06_refund_deep_dive.py     Splits the refund reviews by reason
├── tagging_prompt.txt         The instructions given to the model
├── requirements.txt           Python packages
├── .env.example               Template for the two API keys
├── LICENSE                    MIT licence
├── docs/
│   ├── EXPLAINED.md           Full explanation of every step
│   ├── findings.md            The 5 findings and the refund deep-dive
│   ├── eval_results.md        Accuracy results and example errors
│   ├── rice.md                How the ideas were scored
│   ├── PRD.md                 Product requirements for the lead feature
│   ├── RailPulse_PRD.pdf      The PRD as a PDF
│   ├── prototype.html         Interactive prototype, in one file
│   └── *.png, *.jpeg          Confusion matrix and dashboard screenshots
├── powerbi/
│   ├── DASHBOARD_GUIDE.md     How to build the dashboard
│   └── *.csv                  Summary data, without review text or IDs
└── data/                      Created when you run the scripts, not in this repository
```

## Run it yourself

You need Python 3.11 or newer (tested on 3.14) and free API keys from [Google AI Studio](https://aistudio.google.com) and [Groq](https://console.groq.com).

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
Copy-Item .env.example .env    # then paste both keys into .env
```

Run the scripts in order with `.\.venv\Scripts\python`:

| Step | Script | What it does |
|---|---|---|
| 1 | `01_collect.py` | Downloads, cleans and samples the reviews |
| 2 | `02_tag.py` | Tags each review with Gemini (about 10 minutes) |
| 3 | `03_make_eval_sheet.py` | Picks 100 reviews to check |
| 4 | `04_score_eval.py` | A second model labels them and builds `data/label_tool.html`. Open it, settle the disagreements, move the downloaded file into `data/`, then run the script again for the score |
| 5 | `05_analyse.py` | Groups pain points into themes and writes the Power BI CSVs |
| 6 | `06_refund_deep_dive.py` | Splits the refund reviews into sub-reasons |

**The full review data is not in this repository.** It stays local, in the git-ignored `data/` folder. The docs include a few short, anonymous excerpts from public Play Store reviews as evidence. Running the scripts recreates the data, but with today's newest reviews, so your numbers will differ from the ones above. To start again with fresh reviews, delete the whole `data/` folder first.

## Tech stack

Python (pandas, matplotlib, google-play-scraper), Gemini API for tagging, Groq API for the second model, Power BI, and HTML, CSS and JavaScript for the prototype.

## Limitations

- **Short time span:** three apps cover only 5 to 12 weeks, so no trends are shown.
- **Accuracy is an upper estimate,** from a sample of 100 reviews. The grouping into themes was not scored.
- **No category for feature requests,** so they end up in other categories.
- **Reviews are not all users.** They show what reviewers report, not how often problems happen.

## Next steps

- Add a `feature_request` category and re-tag.
- Collect reviews over several months to show trends.
- Run the 5 planned interviews (see the [PRD](docs/PRD.md#planned-validation)), then A/B test the outcome table.

## License

[MIT](LICENSE)
