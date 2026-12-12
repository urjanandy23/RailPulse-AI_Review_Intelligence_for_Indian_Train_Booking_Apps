# Dashboard guide

How to build the 4-page RailPulse dashboard in Power BI Desktop (free, Windows). No experience needed.

## Files

| File | One row per | Used on page |
|---|---|---|
| `reviews_for_powerbi.csv` | Review (no review text) | 1, 4 |
| `top_pain_points.csv` | App and theme (up to 15 per app) | 2 |
| `stage_summary.csv` | App and journey stage | 3 |
| `rating_summary.csv` | App and star rating | 4 |

Percentages are stored as numbers from 0 to 100, so 32.5 means 32.5%.

## Load the data

1. Open Power BI Desktop and choose **Blank report**.
2. **Home > Get data > Text/CSV**, pick `reviews_for_powerbi.csv`, then click **Load**.
3. Repeat for the other three files.
4. Open **Model view** (left edge). If Power BI has drawn lines between the tables, right-click each line and choose **Delete**. The tables are separate summaries and don't need to be linked.
5. Go back to **Report view**.

## Add three measures

A measure is a formula that recalculates for whatever is selected on the page. In the **Data** pane, right-click `reviews_for_powerbi`, choose **New measure**, paste one formula and press Enter. Repeat for each.

**1. Number of reviews**

```dax
Total Reviews = COUNTROWS(reviews_for_powerbi)
```

- `Total Reviews =` names the measure.
- `COUNTROWS(...)` counts the rows in the table. Each row is one review.

**2. Average rating**

```dax
Average Rating = AVERAGE(reviews_for_powerbi[rating])
```

- `AVERAGE(...)` takes the mean of the `rating` column.

**3. Share of negative reviews**

```dax
% Negative =
DIVIDE(
    CALCULATE([Total Reviews], reviews_for_powerbi[sentiment] = "negative"),
    [Total Reviews]
)
```

- `DIVIDE(a, b)` divides a by b, and returns blank instead of an error if b is 0.
- `CALCULATE([Total Reviews], ...)` counts reviews again, but only those where `sentiment` is "negative".
- The second `[Total Reviews]` counts all the selected reviews.
- Select the measure and click **%** in **Measure tools** so that 0.514 shows as 51.4%.

## Page 1: Overview

1. Add three **Card** visuals with `Total Reviews`, `Average Rating` and `% Negative`.
2. Add a **Slicer** with `reviews_for_powerbi[app]`, so you can pick one app.
3. Add a **Clustered bar chart**: Y-axis `app`, X-axis `Average Rating`.

**Check:**

| App | Total Reviews | Average Rating | % Negative |
|---|---|---|---|
| All apps | 3,594 | 3.10 | 51.4% |
| IRCTC Rail Connect | 998 | 2.16 | 79.7% |
| RailYatri | 617 | 2.63 | 61.9% |
| Where is my Train | 997 | 4.04 | 25.0% |
| ixigo Trains | 982 | 3.40 | 43.1% |

## Page 2: Pain points

1. Add a **Slicer** with `top_pain_points[app]`. In **Format > Slicer settings > Selection**, turn on **Single select**.
2. Add a **Clustered bar chart** from `top_pain_points`: Y-axis `theme`, X-axis `reviews`. Sort by `reviews`, descending.
3. Add a **Table** from `top_pain_points` with `theme`, `reviews`, `pct_of_app_reviews`, `avg_rating` and `pct_negative`. Under **Format > Totals**, turn totals off, because adding up averages and percentages makes no sense.

**Check (top theme per app):**

| App | Theme | Reviews | % of app's reviews | Average rating |
|---|---|---|---|---|
| IRCTC Rail Connect | Tatkal booking and high load failures | 324 | 32.5 | 1.45 |
| RailYatri | Incorrect train and status information | 90 | 14.6 | 1.62 |
| Where is my Train | Incorrect train and status information | 231 | 23.2 | 2.41 |
| ixigo Trains | Refund issues and restricted coupons | 119 | 12.1 | 1.13 |

## Page 3: Heatmap of % negative

1. Add a **Matrix** from `stage_summary`: Rows `journey_stage`, Columns `app`, Values `pct_negative`.
2. Under **Format**, turn off row and column subtotals.
3. Under **Format > Cell elements**, turn on **Background color** for `pct_negative`. Click **fx** and choose white for the lowest value and red for the highest.
4. Add a second **Matrix** next to it with the same rows and columns, but `reviews` as the value.

Read the two together. A dark cell with only a few reviews means little: Where is my Train shows 100% negative for `customer_support`, but that is only 2 reviews.

**Check:**

| App | Journey stage | pct_negative | reviews |
|---|---|---|---|
| IRCTC Rail Connect | booking_and_payment | 95.1 | 384 |
| ixigo Trains | cancellation_and_refund | 96.0 | 99 |
| RailYatri | cancellation_and_refund | 100.0 | 64 |
| Where is my Train | live_train_status | 72.8 | 224 |

`praise_only` is 0 for every app, as expected. One cell is blank: Where is my Train has no `ads_and_upselling` reviews.

## Page 4: Ratings and sentiment by app

1. **Star ratings:** add a **100% stacked bar chart** from `rating_summary`: Y-axis `app`, X-axis `reviews`, Legend `rating`.
2. **% negative:** add a **Clustered bar chart**: Y-axis `reviews_for_powerbi[app]`, X-axis `% Negative`.
3. **Pain points in 1-star reviews:** add a **Clustered bar chart**: Y-axis `reviews_for_powerbi[theme]`, X-axis `Total Reviews`. In the **Filters** pane, under **Filters on this visual**, add `rating` and tick only 1, then set `theme` to everything except "No complaint".
4. Add a **Slicer** with `reviews_for_powerbi[app]`. It changes charts 2 and 3; chart 1 always shows all apps.

**Check (1-star share):** IRCTC Rail Connect 62.0%, RailYatri 52.4%, ixigo Trains 35.0%, Where is my Train 17.4%.

**Check (1-star pain points, all apps):**

| Theme | 1-star reviews |
|---|---|
| Tatkal booking and high load failures | 301 |
| Incorrect train and status information | 233 |
| Refund issues and restricted coupons | 190 |
| App crashes and launch errors | 168 |

## Finish

Save as `railpulse.pbix`, and take a screenshot of each page for the README.
