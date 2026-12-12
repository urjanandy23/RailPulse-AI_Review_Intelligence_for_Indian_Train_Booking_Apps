"""
01_collect.py - Fetch, clean and sample Google Play reviews for four Indian train-booking apps.

Input:  none (downloads from Google Play)
Output: data/reviews_raw.csv     (all fetched reviews, git-ignored)
        data/reviews_clean.csv   (all cleaned reviews + week column)
        data/reviews_sample.csv  (up to 1,000 cleaned reviews per app, stratified by week, RailYatri 2026 only;
                                  tagged in 02_tag.py)
Run:    python 01_collect.py
"""
import os
import time

import pandas as pd
from google_play_scraper import Sort, reviews

APPS = {
    "ixigo Trains": "com.ixigo.train.ixitrain",
    "IRCTC Rail Connect": "cris.org.in.prs.ima",
    "RailYatri": "com.railyatri.in.mobile",
    "Where is my Train": "com.whereismytrain.android",
}
FETCH_PER_APP = 6000
SAMPLE_PER_APP = 1000
MIN_WORDS = 5
SEED = 42
# RailYatri gets few reviews a week, so its 6,000 reach back to 2025; keep only 2026 to match the other apps' recency.
RAILYATRI_FROM = "2026-01-01"


def fetch(app_name, package_id):
    result, _ = reviews(package_id, lang="en", country="in", sort=Sort.NEWEST, count=FETCH_PER_APP)
    # Keep only these fields; reviewer names and profile images are never stored.
    return [
        {
            "app": app_name,
            "review_id": r["reviewId"],
            "rating": r["score"],
            "text": r["content"],
            "date": r["at"],
            "thumbs_up": r["thumbsUpCount"],
            "app_version": r["reviewCreatedVersion"],
        }
        for r in result
    ]


def clean(raw):
    df = raw.copy()
    df["text"] = df["text"].fillna("").str.strip()
    steps = {"fetched": len(df)}

    df = df[df["text"] != ""]
    steps["after dropping empty text"] = len(df)

    # Compare case-insensitively so "Good app" and "good app" count as the same text.
    # Duplicates are checked per app: the same complaint posted on two apps is valid feedback for both.
    df = df.drop_duplicates(subset="review_id")
    df = df[~df.assign(key=df["text"].str.lower()).duplicated(subset=["app", "key"])]
    steps["after dropping duplicate text"] = len(df)

    # Very short reviews ("nice", "worst app") carry a rating but no reason, so they can't be tagged with a pain point.
    df = df[df["text"].str.split().str.len() >= MIN_WORDS]
    steps[f"after dropping reviews under {MIN_WORDS} words"] = len(df)

    df["date"] = pd.to_datetime(df["date"])
    # Week = the Monday it starts on, so every app shares the same week labels.
    df["week"] = df["date"].dt.to_period("W-SUN").dt.start_time.dt.strftime("%Y-%m-%d")
    return df.reset_index(drop=True), steps


def sample(df):
    # Each (app, week) keeps the same share of its reviews, so busy weeks don't crowd out quiet ones
    # and the sample's weekly shape matches the full data. Apps under the cap keep every review.
    df = df[(df["app"] != "RailYatri") | (df["date"] >= RAILYATRI_FROM)]
    week_size = df.groupby(["app", "week"])["review_id"].transform("size")
    app_size = df.groupby("app")["review_id"].transform("size")
    df = df.assign(quota=(week_size * (SAMPLE_PER_APP / app_size).clip(upper=1)).astype(int))
    # Shuffle once with a fixed seed, then keep the first `quota` rows of each week: same sample on every run.
    shuffled = df.sample(frac=1, random_state=SEED)
    picked = shuffled[shuffled.groupby(["app", "week"]).cumcount() < shuffled["quota"]]
    return picked.drop(columns="quota").sort_values(["app", "date"]).reset_index(drop=True)


def summarise(name, df):
    print(f"\n{name}:")
    for app_name, g in df.groupby("app"):
        dist = g["rating"].value_counts().sort_index()
        dist_text = "  ".join(f"{star}*: {n} ({n / len(g):.0%})" for star, n in dist.items())
        print(f"- {app_name}: {len(g)} reviews, {g['date'].min():%Y-%m-%d} to {g['date'].max():%Y-%m-%d}, "
              f"{g['week'].nunique()} weeks, avg rating {g['rating'].mean():.2f}\n    {dist_text}")


def main():
    start = time.time()
    os.makedirs("data", exist_ok=True)

    # Reuse the saved download so re-runs give the same sample and eval sheet; delete the file to fetch fresh reviews.
    if os.path.exists("data/reviews_raw.csv"):
        print("Reusing data/reviews_raw.csv (delete it to fetch fresh reviews)")
        raw = pd.read_csv("data/reviews_raw.csv")
    else:
        rows = []
        for app_name, package_id in APPS.items():
            print(f"Fetching {app_name} ({package_id}) ...")
            app_rows = fetch(app_name, package_id)
            print(f"  got {len(app_rows)} reviews")
            rows += app_rows
        raw = pd.DataFrame(rows)
        raw.to_csv("data/reviews_raw.csv", index=False)

    clean_df, steps = clean(raw)
    clean_df.to_csv("data/reviews_clean.csv", index=False)
    sample_df = sample(clean_df)
    sample_df.to_csv("data/reviews_sample.csv", index=False)

    print("\nCleaning steps (all apps):")
    for step, n in steps.items():
        print(f"  {step}: {n}")
    counts = pd.DataFrame({"raw": raw.groupby("app").size(), "clean": clean_df.groupby("app").size(),
                           "sample": sample_df.groupby("app").size()})
    print("\nReviews per app:\n" + counts.to_string())
    summarise("Clean data", clean_df)
    summarise("Sample (what gets tagged)", sample_df)
    # Google Play's lang="en" filter is loose; count reviews written mostly in another script (e.g. Hindi).
    non_latin = sample_df["text"].apply(lambda s: sum(ch.isalpha() and ord(ch) > 127 for ch in s) > 0.3 * len(s))
    print(f"\nSample reviews written mostly in a non-Latin script (kept): {non_latin.sum()}")

    print(f"\nDone in {time.time() - start:.0f}s. Saved data/reviews_raw.csv ({len(raw)}), "
          f"data/reviews_clean.csv ({len(clean_df)}), data/reviews_sample.csv ({len(sample_df)})")


if __name__ == "__main__":
    main()
