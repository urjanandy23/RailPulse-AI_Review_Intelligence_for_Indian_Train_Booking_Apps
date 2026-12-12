# RailPulse — How It Works, Explained

This document explains every step of RailPulse in plain English: what each script does, why each choice was made, and what the numbers mean. It grows as each phase is completed.

---

## 1. Overview

**Question:** What are the biggest pain points for users of Indian train-booking apps, and what feature would fix the biggest one?

**Approach:** Collect real Google Play reviews for four train apps, use a free large language model (LLM) to tag each review with the part of the journey it complains about, check the tags with a second model and a human who settles every disagreement, turn the results into Power BI dashboards, and propose one feature for ixigo Trains, with a prototype, a PRD and an A/B test plan.

```mermaid
flowchart LR
    A["Google Play<br/>4 apps × 6,000 newest reviews"] --> B["01_collect.py<br/>clean + sample by week"]
    B --> C["02_tag.py<br/>Gemini LLM tags each review"]
    C --> D["03_make_eval_sheet.py<br/>100 reviews to check"]
    D --> E["04_score_eval.py<br/>second model judges,<br/>human settles disagreements"]
    C --> F["05_analyse.py<br/>findings + Power BI CSVs"]
    F --> G["Power BI dashboard"]
    F --> H["RICE → PRD + prototype<br/>+ A/B test plan"]
```

| Step | Script | Output |
|---|---|---|
| Collect and clean | `01_collect.py` | `data/reviews_raw.csv`, `data/reviews_clean.csv`, `data/reviews_sample.csv` |
| Tag | `02_tag.py` | `data/reviews_tagged.csv` |
| Evaluate | `03_make_eval_sheet.py`, `04_score_eval.py` | `data/eval_sheet.csv`, `docs/eval_results.md` |
| Analyse | `05_analyse.py` | `powerbi/*.csv`, `docs/findings.md` |
| Refund deep-dive | `06_refund_deep_dive.py` | `powerbi/refund_subreasons.csv`, "Refund deep-dive" in `docs/findings.md` |
| Propose | (written by hand) | `docs/rice.md`, `docs/PRD.md`, `docs/prototype.html` |

---

## 2. Data collection and cleaning

### Source

Reviews come from the Google Play Store, read with the `google-play-scraper` library. Each app is asked for its **6,000 newest reviews** in **English** (`lang="en"`) from **India** (`country="in"`). The data was fetched on 12 December 2026; the newest review is dated 10 December 2026.

**The download is reused.** The first run saves everything it fetches to `data/reviews_raw.csv`. Later runs read that file instead of downloading again, and only fetch fresh reviews if the file has been deleted. Without this, every run would pull whatever the newest reviews are on that day, so the sample would change, new reviews would need tagging, and the labels made for the 100 evaluation reviews would no longer match the data. Reusing the file keeps the sample, the tags and the evaluation labels stable. (Checked: running the script twice produced a byte-for-byte identical `data/reviews_sample.csv`.)

### The four apps

Before collecting, each package ID was checked by fetching the app's details from Google Play and reading its title.

| App (short name) | Package ID | Title on Google Play |
|---|---|---|
| ixigo Trains | `com.ixigo.train.ixitrain` | ixigo Trains, Bus Ticket Book |
| IRCTC Rail Connect | `cris.org.in.prs.ima` | IRCTC Rail Connect |
| RailYatri | `com.railyatri.in.mobile` | Train App: Easy Ticket Booking |
| Where is my Train | `com.whereismytrain.android` | Where is my Train |

**Why MakeMyTrip was replaced by RailYatri.** The original list included MakeMyTrip. In a trial run (1,500 newest MakeMyTrip reviews), only **24 of 515 cleaned reviews (5%)** mentioned trains, IRCTC, rail, PNR or tatkal, while **192** mentioned flights, hotels, buses, cabs or holidays. MakeMyTrip is a general travel app, so its reviews would mostly describe flight and hotel problems and blur a comparison of train apps. RailYatri is a train-focused app (an IRCTC authorised partner), so all four apps now answer the same question.

### Fields kept, and why

| Field | Why we keep it |
|---|---|
| `app` | To compare apps |
| `review_id` | A unique ID, to remove duplicates and to cache tags so no review is tagged twice |
| `rating` | 1–5 stars; used for average rating and to check if a pain point goes with low ratings |
| `text` | The review itself; this is what gets tagged |
| `date` | To sample evenly by week and limit RailYatri to 2026 |
| `thumbs_up` | How many other users found the review helpful (a rough signal of how widely a problem is felt) |
| `app_version` | Lets us later check if a problem is tied to a specific release |

**Not stored:** reviewer names, profile pictures and developer replies. Names and pictures are personal data we don't need; replies aren't user feedback.

### Cleaning rules

Counts are for all four apps together (24,000 reviews fetched).

| Rule | Reviews left | Removed | Why |
|---|---|---|---|
| Fetched | 24,000 | — | |
| Drop empty text | 24,000 | 0 | A review with no text has nothing to tag. None were empty, but the rule stays as a safety net. |
| Drop duplicates | 13,009 | 10,991 | Thousands of reviews are the same few words. The most common were "good" (3,430 times), "nice" (887), "very good" (616), "excellent" (489) and "good 👍" (441). Counting the same text many times would overweight it. |
| Drop reviews under 5 words | 7,331 | 5,678 | Short reviews like "worst app ever" have a rating but no reason, so they can't tell us *what* went wrong. |

How the duplicate rule works:
- Text is compared **ignoring upper and lower case**, so "Good app" and "good app" are the same.
- Duplicates are checked **within each app**. If the same complaint appears on two different apps, it is real feedback about both, so both copies stay.
- Duplicate review IDs are also dropped (there were none).

A word is anything separated by spaces, so "app-crashes" counts as one word. The median cleaned review in the sample is 10 words long.

Finally, a **`week`** column is added: the Monday the review's week starts on (for example, a review on Thursday 12 November 2026 belongs to week `2026-11-09`). Every app uses the same Monday-based weeks. The week column is used for sampling (below).

### Sampling: why we fetch 6,000 but tag fewer

**Why sample at all.** Collecting reviews is free and fast: all 24,000 downloaded in about 22 seconds. Tagging is the slow, limited step, because free LLM APIs cap how many requests and tokens can be used per minute and per day. So we collect widely, then tag a fixed-size sample of **up to 1,000 reviews per app**. The sample covers a longer and fairer stretch of time than simply tagging the newest reviews would.

The sample was first set at 1,500 per app. Partway through tagging, Groq's daily token limit showed that tagging 4,595 reviews would take about 2.6 days, so the size was lowered to 1,000 per app (see section 3, "Free-plan limits"). Because the reviews are shuffled with the same seed, the 1,000-per-app sample is exactly the first part of the old 1,500-per-app sample in every week, so the week balance stays correct. (In the end every review was re-tagged with a single model; see section 3.)

**Why stratify by week.** "Stratified by week" means each week keeps the same share of its reviews. If 20% of an app's cleaned reviews are from one week, about 20% of its sample is from that week too. A plain random sample could, by chance, take too many reviews from one week and too few from another. If that week had an outage or a bad release, its complaints would look bigger than they really are. Checked after sampling: for every app, each week's share of the sample is within 0.05 percentage points of its share in the cleaned data.

**How the numbers are worked out.** For each app, the sampling rate is `1,000 ÷ number of cleaned reviews` (capped at 100%). Each week keeps `reviews that week × sampling rate`, rounded down. Rounding down means an app can end slightly under 1,000 (IRCTC: 998), but never over.

**Why a fixed seed.** The reviews are shuffled randomly before picking. The shuffle uses a fixed seed (`42`), a starting number for the random generator. With the same seed and the same input, the shuffle and the sample come out identical on every run, so anyone can reproduce our numbers.

**Apps with fewer reviews.** ixigo Trains has only 982 cleaned reviews, which is under 1,000, so it keeps all of them.

### Why RailYatri is limited to 2026

RailYatri gets far fewer reviews than the others: about 5–13 cleaned reviews a week recently, compared with hundreds for IRCTC and Where is my Train. Because of that, its 6,000 newest reviews reach back to **March 2025**, while the other apps' reviews cover only the last 5–12 weeks. Using all of them would mix in complaints that may already be fixed, and would compare RailYatri's last 21 months with the other apps' last few weeks.

So we keep **only RailYatri's 2026 reviews**, and **all** of them (no sampling, because there are fewer than 1,000): **617 reviews**. That drops the **1,174** cleaned reviews from 2025. It is still a longer period than the other apps cover, but it is recent and enough to count pain points reliably.

### Final sample (tagged in the next step)

| App | Fetched | Cleaned | Sample | Date range | Weeks | Avg rating |
|---|---|---|---|---|---|---|
| IRCTC Rail Connect | 6,000 | 2,514 | 998 | 12 Nov – 10 Dec 2026 | 5 | 2.16 |
| Where is my Train | 6,000 | 2,044 | 997 | 3 Nov – 10 Dec 2026 | 6 | 4.04 |
| ixigo Trains | 6,000 | 982 | 982 | 26 Sep – 10 Dec 2026 | 12 | 3.40 |
| RailYatri | 6,000 | 1,791 | 617 | 1 Jan – 10 Dec 2026 | 50 | 2.63 |
| **Total** | **24,000** | **7,331** | **3,594** | | | |

The "Weeks" column counts calendar weeks that contain at least one review.

### Known limitations of the data (so far)

- **Non-English reviews are kept.** Google Play's English filter is loose. **76** sampled reviews are written mostly in another script such as Hindi (more than 30% of their characters are non-Latin letters). We keep them; the model can usually still read them, but tagging may be less accurate for them.
- **Different time periods per app.** IRCTC covers 5 weeks and RailYatri almost a year, so pain-point counts reflect different periods for each app.
- **No trend over time.** A weekly trend was planned and then dropped. All four apps only overlap from 9 November to 10 December 2026. Leaving out the partial first and last weeks (the fetch stops partway through a week, and the week starting 7 December had not ended) leaves just **3 full shared weeks** (16 November – 6 December), with only 8–13 RailYatri reviews per week. That is too short and too thin to call anything a trend. The dashboard shows ratings and sentiment by app instead. Collecting reviews over several months would make a trend possible (see Next steps).
- **The MakeMyTrip numbers** above come from a trial run whose data was not kept, because MakeMyTrip was then removed.
- **The data is a snapshot** of 12 December 2026. To refresh it, delete the whole `data/` folder and run all the scripts again. All counts will change, and the evaluation must be redone.

---

## 3. LLM tagging

`02_tag.py` reads `data/reviews_sample.csv`, sends the reviews to a large language model in batches of 20, and saves three labels for every review to `data/reviews_tagged.csv`.

### Why an LLM

Reviews are short, informal and often in Hinglish ("tatakal booking can't be done", "refund app mai dikha raha hai"). Keyword rules break on spelling mistakes, mixed languages and negation, and labelling 3,594 reviews by hand would take days. An LLM reads each review the way a person would, and can follow written definitions and examples. The cost is that it makes mistakes, which is why section 4 checks a sample of its labels.

### Provider and model

**Final choice: Google's Gemini API (free tier), model `gemini-3.5-flash-lite`, for all 3,594 reviews.**

Getting there took three steps:

| Step | Provider and model | What happened |
|---|---|---|
| 1 | Groq, `llama-3.1-8b-instant` (planned) | Groq returned `404 model_not_found`: the model is no longer on Groq's free plan. |
| 2 | Groq, `openai/gpt-oss-20b` | Worked well, but hit Groq's daily limit of 200,000 tokens after 1,779 reviews (see "Free-plan limits" below). Finishing would have taken more than a day. |
| 3 | Gemini, `gemini-3.5-flash-lite` | All 3,594 reviews tagged in about 10 minutes. |

- **Why `gpt-oss-20b` at step 2.** It was the fastest production model on Groq that supports JSON output. It is a "reasoning" model: it thinks before it answers, and those hidden thinking tokens count against the free limits, so `reasoning_effort` was set to `"low"`.
- **Why Gemini at step 3.** The project had to finish in one day, and Groq's daily allowance was used up. Gemini's free tier has separate limits. `gemini-3.5-flash-lite` is listed by Google as stable and as its "fastest, most cost-effective 3.5 model", it supports JSON output, and its thinking can be set to `"minimal"` (thinking tokens are billed as output, and tagging doesn't need them).
- **No mixing.** All 3,594 reviews were re-tagged with Gemini, including the 1,281 that Groq had already tagged. The Groq tags are kept in `data/tag_cache.jsonl` as a record but are not used in any result. On those 1,281 reviews, the two models chose the same journey stage only **80.7%** of the time, so about 1 in 5 reviews would have been labelled differently depending on the model. Mixing models would have made apps hard to compare.
- **Privacy.** Google's pricing page says content sent on the free tier is used to improve Google's products. We only send public review text, with no names or other reviewer details.

### The categories

Each review gets exactly one **journey stage**: the part of the train-app journey it is mainly about.

| Journey stage | Covers |
|---|---|
| `search_and_discovery` | Finding trains, routes, seat availability, fares, search results, filters |
| `booking_and_payment` | Passenger details, the booking flow, tatkal booking, payment failures, money deducted but no ticket, hidden or high fees |
| `waitlist_and_confirmation` | Waitlist or RAC status, chances of confirmation, confirmation predictions, chart preparation, PNR status |
| `cancellation_and_refund` | Cancelling tickets, refund amount, refund delays, cancellation charges, TDR |
| `live_train_status` | Running status, train location, delay times, arrival times, platform numbers, offline tracking |
| `app_performance_and_bugs` | Crashes, freezing, slowness, server down, error messages, login, OTP or captcha problems, bugs after an update |
| `customer_support` | Contacting support, no reply, unhelpful agents or chatbot, complaints left unresolved |
| `ads_and_upselling` | Too many ads or pop-ups, promotional notifications, pushing paid add-ons, insurance or subscriptions |
| `praise_only` | Only praise: no complaint, request or negative point at all |
| `other` | Not about using the app (train cleanliness, food, railway staff, crowding), off-topic or unclear |

Login, OTP and captcha problems are placed under `app_performance_and_bugs` rather than booking, because Where is my Train users don't book tickets, so "booking" wouldn't fit every app.

It also gets a **sentiment** (`positive`, `neutral` or `negative`: the overall tone of the text) and a **pain point**: the main problem in 3–6 lowercase words, or `"none"` if there is no complaint. The model is **not** shown the star rating, so sentiment comes from the text alone and can be checked against the rating (see Results).

### How the prompt works

The whole prompt is in `tagging_prompt.txt` and is sent as the model's **system instruction** (standing instructions that apply to every request). It has five parts:

1. **The task**: what the input looks like and the three labels to return.
2. **Definitions** of the 10 journey stages (the table above).
3. **Rules** for hard cases: pick the stage of the main complaint; `praise_only` only when there is no complaint at all; `praise_only` always has pain point `"none"`; Hindi and Hinglish reviews get an English pain point.
4. **Examples**: one per stage, plus one review that mixes praise with a complaint. Examples show the model what a good answer looks like, which works better than definitions alone.
5. **The exact output format** (a JSON object, shown below).

The reviews themselves are sent as the user message, as a JSON list.

### Prompt iteration

The first version of the prompt was tested on 20 reviews with Groq's `gpt-oss-20b`. Review #20, "good app very expensive…", was tagged `praise_only` even though it complains about price. The rule about `praise_only` was tightened to say it is **only** for reviews with no complaint, request or negative point at all ("expensive", "need SMS", "network problem" all count), and review #20 was added as an example of praise with a complaint. The same 20 reviews were then re-tagged:

| # | Review | Before | After |
|---|---|---|---|
| 2 | "very good network main problem" (IRCTC 5★) | praise_only, positive, none | app_performance_and_bugs, negative, "network main problem" |
| 6 | "Very nice app. Need sms for seat no. & bogie no…" (ixigo 5★) | booking_and_payment, neutral, "request seat no sms" | booking_and_payment, neutral, "sms seat number" |
| 20 | "good app very expensive time table cleaning…" (ixigo 5★) | praise_only, positive, none | booking_and_payment, negative, "tickets too expensive" |

The other 17 rows did not change. #20 improving is expected, since it is now an example in the prompt; #2 is the better evidence, because it is not in the prompt and still moved from praise to a complaint. After the switch to Gemini, the same 20 reviews got the same journey stage as Groq in 19 of 20 cases, with the same prompt.

### Batching and JSON output

- **Batches of 20.** The prompt is about 1,500 tokens long and is sent with every request. Sending 20 reviews at once shares that cost across 20 reviews and needs 20 times fewer requests, which matters because Gemini's free tier allows only 15 requests a minute. 20 is still small enough for the model to keep track of every review.
- **Short ids.** Each review in a batch is numbered 1–20 instead of using its long Google Play ID. That saves tokens, and short numbers are easier for the model to copy back correctly. The script maps them back to the real IDs.
- **JSON output.** The request asks for JSON (`response_mime_type="application/json"`), so the answer is machine-readable rather than free text. **JSON** is a simple text format for structured data, like `{"id": 1, "sentiment": "negative"}`.
- **Validation.** Each answer is only accepted if its id is between 1 and the batch size, its journey stage and sentiment are from the allowed lists, and its pain point is a non-empty string. Anything else is treated as missing.
- **Temperature 0.** Temperature controls randomness; 0 means the model always picks its most likely answer, so the labels are as consistent as possible.

### Retries and caching

- **Cache.** Every accepted tag is appended to `data/tag_cache_gemini.jsonl` (one JSON line per review) straight after each batch. If the script stops for any reason, re-running it skips every review already in the cache, so at most one batch of work is lost.
- **Passes.** Reviews whose answer was missing or invalid are tried again in a second pass, and a third if needed.
- **429 (per-minute limit).** The script waits 10 seconds, then 20, 40 and so on (this is called exponential **backoff**), and retries the same batch. If Google says the *daily* limit is reached, the script stops at once with Google's message, because waiting a few minutes won't help.
- **503 (server overloaded).** The first Gemini run crashed after 460 reviews with `503 UNAVAILABLE`: "This model is currently experiencing high demand… Please try again later." This is a temporary problem on Google's side. 503 errors now get the same wait-and-retry as a per-minute 429. Nothing was lost, because the 460 reviews were already in the cache.
- **Invalid JSON.** If the answer can't be read as JSON, the batch's reviews stay untagged and are retried in the next pass.

### Worked example

A batch of 20 is shortened to 3 here for readability. These are real reviews and the labels stored in `data/reviews_tagged.csv`.

What goes in (the user message):

```json
[
  {"id": 1, "text": "tatakal booking can't be done"},
  {"id": 2, "text": "does not provide the exact platform number on time , especially during evening"},
  {"id": 3, "text": "good app very expensive time table cleaning every day most valuable trains"}
]
```

What comes out:

```json
{"results": [
  {"id": 1, "journey_stage": "booking_and_payment", "sentiment": "negative", "pain_point": "tatkal booking fails"},
  {"id": 2, "journey_stage": "live_train_status", "sentiment": "negative", "pain_point": "inaccurate platform number updates"},
  {"id": 3, "journey_stage": "booking_and_payment", "sentiment": "neutral", "pain_point": "tickets too expensive"}
]}
```

The script checks each result, maps ids 1–3 back to the real review IDs, writes each one to the cache, and finally joins the labels onto the sample to make `data/reviews_tagged.csv`.

### Free-plan limits, and why the sample was reduced

Groq's free plan limits how much each account can use. We found three limits for `openai/gpt-oss-20b`:

| Limit | Value | Where we found it |
|---|---|---|
| Requests per day | 1,000 | Response headers of a test request |
| Tokens per minute | 8,000 | Response headers of a test request |
| **Tokens per day** | **200,000** | The 429 error message, once we hit it. It was not in the response headers. (Groq's rate-limits page does list it; we missed it when planning the run.) |

A **token** is a piece of a word (roughly ¾ of an English word); everything sent to and returned by the model is counted in tokens, including the model's hidden reasoning.

The first full run tagged **1,779 reviews** in about an hour before hitting the daily limit, using **198,831 tokens**: about **112 tokens per review** (the prompt, the review text and the answer, shared across each batch of 20). The per-minute limit only slowed the run down; the daily limit stopped it.

At 112 tokens per review, the original sample of 4,595 reviews needed about 515,000 tokens, which is **about 2.6 days** of the free daily allowance. So the sample was reduced from 1,500 to **1,000 reviews per app** (3,594 reviews in total):

- **1,281** of the new sample had already been tagged by Groq.
- **2,313** would still have needed tagging: about 259,000 tokens, or **about 1.3 days** at 200,000 tokens a day.

That was still too slow to finish in one day, so all tagging was moved to Gemini (see "Provider and model" above), and every review was re-tagged there. The Groq tags were not used.

**Why we reduced the sample instead of mixing models.** Groq's other models (such as `openai/gpt-oss-120b`) have their own separate limits, so splitting the reviews across two models would finish faster. But two models label the same review differently. If one app's reviews were tagged by one model and another app's by a second model, a difference between the apps could come from the models rather than from the users, and our 100-review accuracy check would only describe one of them. Using one model for every review keeps the comparison between apps fair. *Assumption:* 1,000 reviews per app (617 for RailYatri) is still enough to rank each app's main pain points. We also did not upgrade to Groq's paid tier, to keep the project free to reproduce.

On Gemini's free tier, the 429 messages showed a limit of **15 requests per minute** for `gemini-3.5-flash-lite`. We never hit a daily limit. Google's docs don't list the free-tier numbers; they are only shown in Google AI Studio.

### Results

| Check | Result |
|---|---|
| Reviews tagged | **3,594 of 3,594** (460 in the first run, 3,134 in the second) |
| Failed (no valid tag after 3 passes) | **0** |
| Retried (needed a second pass) | **0** |
| 429 waits (per-minute limit) | **15** (1 in the first run, 14 in the second) |
| 503 errors (server overloaded) | **1** (crashed the first run; 0 in the second, after the retry was added) |
| Batches with invalid JSON | **0** |
| Total time | about **10 minutes** (68 s + 549 s), about 350 reviews a minute |

Every row in `data/reviews_tagged.csv` was checked: 3,594 rows, the same review IDs as the sample with none repeated, and every journey stage, sentiment and pain point present and valid.

**Journey stages (all apps):**

| Journey stage | Reviews | % |
|---|---|---|
| praise_only | 1,430 | 39.8% |
| booking_and_payment | 627 | 17.4% |
| app_performance_and_bugs | 619 | 17.2% |
| live_train_status | 334 | 9.3% |
| cancellation_and_refund | 182 | 5.1% |
| search_and_discovery | 111 | 3.1% |
| other | 101 | 2.8% |
| customer_support | 75 | 2.1% |
| waitlist_and_confirmation | 66 | 1.8% |
| ads_and_upselling | 49 | 1.4% |

**Sentiment:** 1,849 negative, 1,521 positive, 224 neutral.

**Sanity check: sentiment against star rating.** The model never saw the ratings, yet the share of reviews it called negative follows them closely: 98.1% of 1★ reviews, 89.3% of 2★, 79.7% of 3★, 34.7% of 4★ and 5.1% of 5★. That suggests the sentiment labels are sensible.

**Pain points:** 2,066 reviews have a pain point other than "none". 106 of them (5.1%) are outside the 3–6 word range, mostly slightly too long (100 have 7 or more words, such as "app shows white screen and fails to open"). These are kept as they are. Every `praise_only` review has pain point "none", as the prompt requires. 98 reviews outside `praise_only` have pain point "none" (for example, unclear or off-topic reviews tagged `other`).

### Notes on the tags

- **Context affects the wording.** "tatakal booking can't be done" got the pain point "unable to book tatkal tickets" in the 20-review check but "tatkal booking fails" in the full run. The meaning is the same, but the model's answer depends a little on the other reviews in the same batch, even at temperature 0. This is why similar pain points are grouped into themes before counting (section 5).
- **Known error type.** In the 20-review check, a server outage during tatkal booking was tagged `booking_and_payment`, though the prompt puts server problems under `app_performance_and_bugs`. Errors like this are measured in section 4.

---

## 4. Evaluation

### Why we check the AI

Every finding in this project is a count of Gemini's labels. If the labels are often wrong, the counts are wrong too, so we need to know how often Gemini is right and which categories it mixes up.

### The sample

`03_make_eval_sheet.py` picks **100 tagged reviews, 25 per app**, at random with a fixed seed (42). Every app gets the same number so that each one is checked equally. The sheet leaves out Gemini's labels.

### The method: model-assisted labelling with human adjudication

This is **not** fully manual labelling. A second model labelled the sample, and a human decided only where the two models disagreed:

1. **A second model labels the same 100 reviews.** The judge is `openai/gpt-oss-120b` on Groq: a larger model from a different company than Gemini. It gets the same prompt and the same batch size, and it never sees Gemini's labels.
2. **Where both models agree, that label is accepted as the reference.** This happened for **86 of 100** reviews.
3. **Where they disagree, a human decides.** For the other **14**, a small page (`data/label_tool.html`) shows the review and the two candidate labels in random order, without saying which model gave which. The human picks one, or chooses "Neither" and picks from all 10 categories.
4. **Gemini is scored against the resulting 100 reference labels.**

Labelling all 100 by hand would have been stronger evidence, but it takes much longer. This method spends the human's time on the reviews where an error is most likely.

### Results

The full tables are in [eval_results.md](eval_results.md).

| Measure | Result |
|---|---|
| **Gemini's accuracy against the reference labels** | **94 of 100 (94%)** |
| Accuracy on reviews that are not pure praise | 48 of 52 (92%) |
| Human sided with Gemini / the judge / neither | 8 / 6 / 0 of 14 |

- **Agreement % (accuracy)** is the share of the 100 reviews where Gemini's label matches the reference label.
- **Why the second row matters.** Almost half the sample (48 reviews) is pure praise, which is easy to spot. The 92% is closer to how well Gemini sorts complaints, which is what the findings rely on.
- **Per category.** The larger categories do well: `praise_only` 46 of 48, `app_performance_and_bugs` 17 of 18, `booking_and_payment` 12 of 12, `live_train_status` 7 of 7. `other` is the weakest (2 of 4). Six categories have 5 reviews or fewer, so their scores are only a hint.

**How to read the confusion matrix** (`docs/confusion_matrix.png`). Each row is a reference label and each column is the label Gemini gave. Numbers on the diagonal are correct; any number off the diagonal is a mistake, and its position shows which two categories were mixed up.

**What went wrong.** There were 6 errors, and no pair of categories was confused twice. Typical causes: following the topic instead of the main point ("very fast pnr current status" is praise, not a waitlist complaint), and guessing a category for a vague review instead of using `other`.

### Insight: feature requests have no category

Settling the disagreements by hand showed a gap in the categories themselves: there is **no category for feature requests or design suggestions**. "night mode feature aana chahie" ("there should be a night mode feature") is not a bug, but Gemini put it in `app_performance_and_bugs` and the judge in `other`. Neither fits well. Reviews like this are forced into `other` or a wrong category, so feature requests are hidden in our counts. An accuracy score alone would not have shown this, because the score only measures how well the model uses the categories it is given. The categories were left unchanged for this version (see section 9).

### Limitations of this method

- **Shared mistakes are not caught.** If both models gave the same wrong label, it is accepted as correct. Nobody checked the 86 agreed reviews by hand.
- **So the accuracy is probably a little too high.** Gemini is automatically counted as right on all 86 agreed reviews, which means its score cannot come out below 86%, whatever the human decides on the other 14.
- **The judge is not fully independent.** Both models follow the same prompt, so an unclear definition can mislead both in the same way.
- **100 reviews is a small sample**, and rare categories have only a few examples, so their individual scores are rough.

---

## 5. Analysis

`05_analyse.py` turns `data/reviews_tagged.csv` into four CSVs for Power BI. The findings are written up in [findings.md](findings.md), and [DASHBOARD_GUIDE.md](../powerbi/DASHBOARD_GUIDE.md) explains how to build the dashboard.

### Grouping pain points into themes

Gemini described each complaint in its own words, so 2,066 reviews with a complaint have **1,721 different pain points**. "unable to book tatkal tickets" and "tatkal booking fails" mean the same thing but would be counted separately, and almost every count would be 1.

So the list of 1,721 pain points is sent to Gemini in **one call**. It first defines a set of themes, then gives every pain point one theme. It returned **15 themes** and skipped none.

| Pain point | Theme |
|---|---|
| unable to book tatkal tickets | Tatkal booking and high load failures |
| tatkal booking fails | Tatkal booking and high load failures |
| refund not received after cancellation | Refund issues and restricted coupons |

- **Why one call.** The model sees the whole list at once, so the themes are consistent. Separate calls could invent different names for the same theme.
- **Why a lookup file.** The result is saved to `data/pain_point_themes.csv` and reused. Re-running the script gives the same themes and the same numbers. Delete the file to group again.
- **No complaint.** Reviews with pain point "none" get the theme "No complaint" and are left out of the pain-point rankings.

**Limitation:** the themes were read through but not scored like the journey stages. Some are broad: "Incorrect train and status information" holds wrong live locations and platform numbers, but also wrong seat availability. A few pain points could fit two themes (for example "money deducted but ticket not booked and no refund" is under payments, not refunds).

### The four CSVs

| File | One row per | Rows |
|---|---|---|
| `reviews_for_powerbi.csv` | Review | 3,594 |
| `stage_summary.csv` | App and journey stage | 39 |
| `top_pain_points.csv` | App and theme (up to 15 per app) | 53 |
| `rating_summary.csv` | App and star rating | 20 |

`reviews_for_powerbi.csv` leaves out the review text and the review ID, because both could lead back to the person who wrote the review.

### How each metric is calculated

| Metric | Formula |
|---|---|
| `reviews` | Number of reviews in the group |
| `pct_of_app_reviews` | Reviews in the group ÷ **all** of that app's reviews × 100 |
| `avg_rating` | Sum of star ratings in the group ÷ number of reviews in the group |
| `pct_negative` | Reviews in the group with negative sentiment ÷ reviews in the group × 100 |

Example: ixigo Trains has 119 refund reviews out of 982, so `pct_of_app_reviews` is 119 ÷ 982 × 100 = 12.1.

Percentages are used to compare apps because the apps have different numbers of reviews (RailYatri has 617, the others almost 1,000).

### Checks

- `stage_summary.csv`, `rating_summary.csv` and `reviews_for_powerbi.csv` each add up to **3,594** reviews, and every count matches `data/reviews_tagged.csv`.
- `top_pain_points.csv` adds up to **2,066**, the number of reviews with a complaint.
- Every quote in `findings.md` was checked word for word against the data.

---

## 6. Product proposal

### From findings to ideas

The proposal is for ixigo Trains, so it starts from that app's largest pain-point theme: **refunds** (finding 4 in [findings.md](findings.md)), with 119 of 982 reviews (12.1%) and an average rating of 1.13.

"Refunds" covers different problems, so `06_refund_deep_dive.py` sorted the 119 reviews by main reason:

| Main reason | Reviews | Idea |
|---|---|---|
| Add-on terms differed from what the user expected | 58 (48.7%) | A. Refund outcomes at checkout |
| Refund late or not received | 37 (31.1%) | C. Late refund help (later, validate first) |
| Coupon limits | 13 (10.9%) | B. Coupon expiry reminder (next) |
| Refund denied or reduced by a rule | 10 (8.4%) | Covered by extra rows in A |
| Other | 1 (0.8%) | |

### How the idea changed

The first idea was a "refund preview" showing what you would get back before paying. Looking at the live app on 12 December 2026 showed that **most of it already exists**: the add-on screen shows the split between money and coupon for a fully waitlisted ticket. Proposing it again would have added little.

So the feature was narrowed to what is still missing: the train amounts first (the headline amount is for flight or bus), every outcome and not just the fully waitlisted one, and the key coupon limits on the main screen. It was renamed **Refund outcomes at checkout**. The lesson: check the live product before proposing a feature, because reviews don't show what the app already does.

The second idea was narrowed for the same reason. It began as a refund tracker with a status, dates and a reference number. ixigo's public pages and a few reviews suggest that all three already exist in some form, although we haven't seen the refund screen itself. What is clearly missing is help once a refund is late, so it became **Late refund help**: the refund's own reference number (not the payment's), and a one-tap case where ixigo follows up with the bank and the user sees the case status.

### How RICE works, with our scores

**Score = Reach × Impact × Confidence ÷ Effort.** For the lead feature: 59 × 1 × 80% ÷ 2 = **23.6**.

| Idea | Reach | Impact | Confidence | Effort | Score |
|---|---|---|---|---|---|
| **A. Refund outcomes at checkout** | 59 | 1 | 80% | 2 | **23.6** |
| B. Coupon expiry reminder | 13 | 0.5 | 50% | 0.5 | 6.5 |
| C. Late refund help | 11 | 0.5 | 80% | 3 | 1.5 |
| D. Coupon assistant (dropped) | 13 | 1 | 50% | 3 | 2.2 |

- **Reach** is the only part based on data: reviews mainly about the problem, per 1,000 ixigo Trains reviews. Using reviews to stand in for users is itself an assumption.
- **Impact, Confidence and Effort** are assumptions, explained one by one in [rice.md](rice.md).
- The original refund preview scored 48.8. The new score is lower because the app already does part of the job, so the Impact was cut from 2 to 1.
- Late refund help scored 10.1 as a refund tracker. Reach fell from 38 to 11: only 14 of the 37 late-refund reviews describe chasing support or getting no help, and 3 of those are about flights or food orders. Impact fell from 1 to 0.5, because basic status appears to exist already.

A stays first in every case tested in [rice.md](rice.md). **The roadmap follows the scores:** now A, next B, and later C. C stays on the list because it is the only idea for users whose refund is late, but it should go ahead only if the live refund screen confirms the gap.

### What was produced

- **[prototype.html](prototype.html):** a one-page case study with clickable before and after screens. "Before" describes the live add-on screen in a generic style. "After" shows the outcome table, the coupon reminder (next) and Late refund help (later), with the review numbers behind each choice. The refund screens, dates, charges and case details are made-up examples.
- **[PRD.md](PRD.md):** the roadmap, problem, current state, solution, metrics, A/B test, rollout, stakeholders and risks, plus a plan for 5 user interviews. The interviews have not been done yet. The plan says what to do if they disagree with the reviews.

### Design choices in the prototype page

- **It reads as a case study, top to bottom.** Problem, today's screen, the redesign, what we'd measure, roadmap. A reader sees why the feature exists before trying it, and each section answers the question the last one raises.
- **Numbered callouts replace a sidebar.** Each number sits on the exact part of the screen it describes, so the reason and the design are seen together. Red numbers mark the three gaps today, and navy numbers mark the design choices that answer them. Choosing a callout opens the screen it describes.
- **The look comes from Indian railway tickets and timetables.** Off-white paper, navy ink, thin rules, and a dashed tear line with punched notches between sections. The roadmap is drawn as a route, and its last stretch is dashed because that idea isn't confirmed yet. It suits the subject without copying any app's branding.
- **Each colour has one job.** Green is only for money, amber only for coupons, and red only for warnings. The main complaint is about what comes back as money and what comes back as a coupon, so the colours keep the two apart on every screen. Labels say the same thing in words, so nothing depends on colour alone.
- **Type and layout stay simple and easy to read.** A serif for headings, the device's own sans-serif for text, and monospace only for reference-style numbers, with nothing to download. Text contrast is at least 5.6 to 1, keyboard focus is visible, and on a phone the callouts move below the screen they describe.

### Two choices in the A/B test

- **Everyone who sees the add-on screen is counted, not just buyers.** The table may put some people off buying. Comparing only buyers would compare two different kinds of people, and the result could look good for the wrong reason.
- **Fewer add-on sales is a guardrail, not an automatic failure.** If someone decides not to buy once the conditions are clear, the table has done its job. The business should agree in advance how big a drop is acceptable.

---

## 7. Design decisions

| Decision | Alternatives considered | Trade-off |
|---|---|---|
| **Four train-focused apps** | MakeMyTrip (in the original list) | Only 5% of MakeMyTrip reviews were about trains, so RailYatri replaced it. We lose a big brand but compare like with like. |
| **Fetch 6,000 reviews per app, tag a sample of up to 1,000** | Tag everything; tag only the newest reviews | Tagging is limited by free API quotas. Sampling evenly by week keeps the mix fair, but rare problems have few reviews. |
| **RailYatri limited to 2026** | Use all its reviews, back to March 2025 | More recent and easier to compare, but a smaller sample (617). |
| **No trend chart** | A weekly or monthly trend | All four apps share only 3 full weeks. Ratings and sentiment by app are shown instead. |
| **10 fixed journey stages, plus a free-text pain point** | Free-text topics only | Fixed stages can be counted and checked for accuracy. The pain point keeps the detail. The gap: no stage for feature requests. |
| **LLM: Gemini `gemini-3.5-flash-lite` (free tier), one model for all reviews** | Groq `llama-3.1-8b-instant` (planned; no longer on Groq's free plan: `404 model_not_found`). Groq `openai/gpt-oss-20b` with `reasoning_effort="low"` (fastest Groq production model with JSON support; hit the 200,000 tokens/day limit after 1,779 reviews). Mixing two models to get round the limits. Paying for a higher tier. | Gemini finished all 3,594 reviews in about 10 minutes for free. The cost: free-tier content may be used by Google to improve its products (we only send public review text), and the Groq work was thrown away so that every review is tagged by the same model. Groq and Gemini agreed on the journey stage for only 80.7% of the 1,281 reviews both tagged, so mixing them would have made apps hard to compare. |
| **Thinking kept to the minimum** (`thinking_level="minimal"` on Gemini; `reasoning_effort="low"` on Groq) | The models' default, deeper thinking | Thinking tokens count against free limits and slow each request. Tagging a short review is simple, and the 20-review checks gave sensible labels at the low setting. |
| **Evaluation: second model as judge, human settles disagreements** | Labelling all 100 reviews by hand (planned first) | Far less human time (14 reviews instead of 100), but mistakes shared by both models go unnoticed, so the accuracy figure is likely a little optimistic. |
| **Pain points grouped into themes by one Gemini call** | Counting exact wording; keyword rules; clustering | Simple, and the saved lookup file can be read and checked. The themes were not scored for accuracy. |
| **Plain scripts and CSV files** | A database, a package or a pipeline tool | Easy to read and run step by step. It would need more structure to run every day. |
| **Full review data kept out of the repository; the docs only include a few short, anonymous excerpts** | Committing the full data | Protects the people who wrote the reviews. Anyone re-running the project gets newer reviews, so their numbers will differ. |

---

## 8. Glossary

**Technical terms**

| Term | Meaning |
|---|---|
| **LLM** (large language model) | A program trained on huge amounts of text that can read and write language. Here it reads reviews and labels them. |
| **API** | A way for one program to use another over the internet. Our scripts use Google's and Groq's. |
| **Prompt** | The written instructions given to an LLM. Ours is `tagging_prompt.txt`. |
| **Token** | A piece of a word. LLM use is measured and limited in tokens. |
| **Batch** | A group of reviews sent in one request. We send 20. |
| **JSON** | A simple text format for structured data, easy for programs to read. |
| **Temperature** | How random an LLM's answers are. We use 0, the least random. |
| **Rate limit, 429** | The most requests or tokens allowed in a period. Going over it returns error 429. |
| **503** | An error meaning the server is temporarily overloaded. |
| **Backoff** | Waiting longer after each failed try before trying again. |
| **Cache** | Saved results that are reused, so finished work isn't repeated. |
| **Stratified sample** | A sample that keeps each group's share. Ours keeps each week's share of reviews. |
| **Seed** | A starting number that makes random choices repeatable. |
| **DAX** | The formula language in Power BI. |

**Evaluation terms**

| Term | Meaning |
|---|---|
| **Accuracy** | The share of labels that match the reference labels. |
| **Reference label** | The label treated as correct when scoring. |
| **Judge model** | The second model, which labelled the same reviews so the two could be compared. |
| **Adjudication** | A person deciding which label is right when two disagree. |
| **Confusion matrix** | A table showing which categories get mixed up. |
| **Confidence interval** | The range the true value probably falls in, given the sample size. |

**Product terms**

| Term | Meaning |
|---|---|
| **Pain point** | A specific problem users describe. |
| **Journey stage** | The part of using the app that a review is about, such as booking or refunds. |
| **RICE** | A scoring method: Reach × Impact × Confidence ÷ Effort. |
| **PRD** | Product requirements document: what to build, for whom and why. |
| **Jobs to be done** | What users are trying to achieve, in their own terms. |
| **North star metric** | The one number that best shows whether the feature is working. |
| **Guardrail metric** | A number that must not get worse while improving another. |
| **A/B test** | Showing two versions to random groups of users and comparing results. |
| **Staged rollout** | Releasing to a small share of users first, then to more. |

**Indian railway terms**

| Term | Meaning |
|---|---|
| **IRCTC** | The Indian Railways company that runs online ticket booking. |
| **Tatkal** | A quota of tickets that opens shortly before travel, causing a rush. |
| **Waitlist** | A ticket without a seat yet. It may or may not be confirmed. |
| **RAC** | Reservation Against Cancellation: you can board, but may share a seat. |
| **PNR** | The booking number used to check a ticket's status. |
| **Chart preparation** | When the final seat list is made before departure. |
| **TDR** | Ticket Deposit Receipt: a form for claiming a refund in special cases. |

---

## 9. Limitations and next steps

### Limitations

- **Short time span.** Three of the four apps cover only 5 to 12 weeks, and all four share just 3 full weeks, so no trend over time is shown.
- **Different periods per app.** RailYatri covers almost a year and the others a few weeks.
- **Accuracy is an upper estimate.** The evaluation used model-assisted labelling with human adjudication. Reviews where both models agreed but were both wrong are not caught.
- **No category for feature requests.** They are forced into `other` or a category that doesn't fit, so they can't be counted.
- **Themes were not scored.** The grouping of pain points was read through, not measured.
- **Non-English reviews.** 76 sampled reviews are mostly in a non-Latin script, where tagging may be less accurate.
- **Reviews are not all users.** People who write reviews may differ from typical users, and reviews under 5 words were left out.
- **The product proposal is untested.** RICE inputs other than Reach, and the PRD's impact estimate, are assumptions. No users have been interviewed yet.

### Next steps

- Add a `feature_request` category and re-tag.
- Collect reviews over several months, so that trends can be shown.
- Check a sample of the reviews where both models agreed, to see how often both are wrong.
- Run the 5 interviews planned in the [PRD](PRD.md#planned-validation).
- Test the outcome table with users, then check the live refund screen before deciding on Late refund help.
