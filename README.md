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

**Read more:** [Findings](docs/findings.md) · [PRD](docs/PRD.md) · [Live prototype](https://urjanandy23.github.io/RailPulse-AI_Review_Intelligence_for_Indian_Train_Booking_Apps/prototype.html) · [Accuracy results](docs/eval_results.md) · [Full explanation](docs/EXPLAINED.md)

## The problem

Train apps get thousands of reviews, many of them short, informal and in Hinglish. Star ratings show that users are unhappy, but not why. RailPulse reads the reviews, labels what each one is about, and counts the problems.

## How it works

```mermaid
flowchart LR
    A["Google Play<br/>24,000 reviews"] --> B["Clean and sample<br/>3,594 reviews"]
    B --> C["Gemini tags<br/>stage, sentiment, pain point"]
    C --> D["Second model + human<br/>check 100 tags"]
    C --> E["Group into 15 themes"]
    E --> F["Power BI dashboard<br/>and findings"]
    F --> G["RICE, PRD<br/>and prototype"]
```

## Key findings

1. **Wrong train information** is the most common problem: 437 reviews across all apps, and 63% of Where is my Train's 1-star reviews.
2. **IRCTC struggles at peak load:** 324 of its 998 reviews (32.5%) are about tatkal booking or high load.
3. **Many IRCTC users can't open the app:** 207 reviews (20.7%) report crashes or launch errors.
4. **Refunds are ixigo's largest pain point:** 119 reviews (12.1%), with an average rating of 1.13. Nearly half (58) are mainly about add-on terms that differed from what the user expected, and 37 about late or missing refunds.
5. **Login problems stop RailYatri users:** 66 reviews (10.7%), often at the last step of booking.

## Proposal: refund outcomes at checkout

I split ixigo's 119 refund reviews by reason in a [refund deep-dive](docs/findings.md#refund-deep-dive), then checked what the live app showed on 12 December 2026. The app already shows how a refund splits between money and a coupon, but only for a fully waitlisted ticket, and its headline amount is for flight or bus.

The proposal fills those gaps with **one table before payment**: money back, coupon and add-on fee lost if the ticket is confirmed, partly confirmed or RAC, fully waitlisted, or cancelled.

| Roadmap | Feature | RICE |
|---|---|---|
| **Now** | Refund outcomes at checkout | 23.6 |
| **Next** | Coupon expiry reminder | 6.5 |
| **Later, only if validated in the app** | Late refund help: the refund's own reference number, and a one-tap case when a refund is late | 1.5 |

**[Try the live prototype](https://urjanandy23.github.io/RailPulse-AI_Review_Intelligence_for_Indian_Train_Booking_Apps/prototype.html)** to compare before and after ([source](docs/prototype.html)). The [PRD](docs/PRD.md) covers the current state, metrics, an A/B test, a staged rollout and a plan for user interviews, and [RICE](docs/rice.md) shows how the ideas were scored.

This is an independent concept based on public reviews. It is not affiliated with any of the apps.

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
