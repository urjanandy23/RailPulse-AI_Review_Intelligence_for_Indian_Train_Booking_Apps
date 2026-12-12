"""
05_analyse.py - Group pain points into themes and build the CSVs used by the Power BI dashboard.

Input:  data/reviews_tagged.csv, .env (GEMINI_API_KEY, only needed for the first run)
Output: data/pain_point_themes.csv        (lookup: pain point -> theme, made by one Gemini call and then reused)
        powerbi/reviews_for_powerbi.csv   (one row per review, without the review text or ID)
        powerbi/stage_summary.csv         (app x journey stage)
        powerbi/top_pain_points.csv       (top 15 themes per app)
        powerbi/rating_summary.csv        (app x star rating)
Run:    python 05_analyse.py
"""
import json
import os

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"
THEMES = "data/pain_point_themes.csv"
PROMPT = """You group complaints from Indian train app reviews into themes.
Below is a numbered list of short pain points. First define 15 to 20 clear themes that do not overlap, each named in
2-5 words (for example "Tatkal booking failures"). Include one theme called "General dissatisfaction" for complaints
that name no specific problem, and one called "Other". Then give EVERY numbered pain point exactly one theme.
Return only JSON: {"themes": ["name of theme 1", "name of theme 2"], "assignments": {"1": 2, "2": 1}}
where each assignment is "pain point number": theme number (counting from 1)."""


def make_themes(pain_points):
    load_dotenv()
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    numbered = "\n".join(f"{i}. {p}" for i, p in enumerate(pain_points, start=1))
    response = client.models.generate_content(
        model=MODEL, contents=numbered,
        config=types.GenerateContentConfig(system_instruction=PROMPT, temperature=0,
                                           response_mime_type="application/json"))
    answer = json.loads(response.text)
    names = dict(enumerate(answer["themes"], start=1))
    themes = [names.get(answer["assignments"].get(str(i))) for i in range(1, len(pain_points) + 1)]
    lookup = pd.DataFrame({"pain_point": pain_points, "theme": themes})
    print(f"{len(names)} themes; {lookup['theme'].isna().sum()} of {len(lookup)} pain points were skipped -> 'Other'")
    lookup.fillna({"theme": "Other"}).to_csv(THEMES, index=False)


def summarise(df, by):
    out = df.groupby(by).agg(reviews=("rating", "size"), avg_rating=("rating", "mean"),
                             pct_negative=("sentiment", lambda s: (s == "negative").mean() * 100)).reset_index()
    out.insert(len(by) + 1, "pct_of_app_reviews", out["reviews"] / out["app"].map(df["app"].value_counts()) * 100)
    return out.round({"pct_of_app_reviews": 1, "avg_rating": 2, "pct_negative": 1})


def main():
    os.makedirs("powerbi", exist_ok=True)
    df = pd.read_csv("data/reviews_tagged.csv")
    if not os.path.exists(THEMES):
        make_themes(sorted(set(df["pain_point"]) - {"none"}))
    df = df.merge(pd.read_csv(THEMES), on="pain_point", how="left")
    no_theme = df["theme"].isna()
    assert (df.loc[no_theme, "pain_point"] == "none").all(), f"{THEMES} is out of date; delete it and run again"
    df.loc[no_theme, "theme"] = "No complaint"

    # The text and review ID are left out: both could lead back to the person who wrote the review.
    df["date"] = df["date"].str[:10]
    reviews = df[["app", "rating", "date", "thumbs_up", "journey_stage", "sentiment", "pain_point", "theme"]]
    stages = summarise(df, ["app", "journey_stage"])
    ratings = summarise(df, ["app", "rating"]).drop(columns="avg_rating")
    top = summarise(df[df["theme"] != "No complaint"], ["app", "theme"])
    # Shares are of ALL the app's reviews, not just those with a complaint.
    top["pct_of_app_reviews"] = (top["reviews"] / top["app"].map(df["app"].value_counts()) * 100).round(1)
    top = top.sort_values(["app", "reviews"], ascending=[True, False]).groupby("app").head(15)

    assert stages["reviews"].sum() == ratings["reviews"].sum() == len(reviews) == len(df)
    for name, table in [("reviews_for_powerbi", reviews), ("stage_summary", stages),
                        ("top_pain_points", top), ("rating_summary", ratings)]:
        table.to_csv(f"powerbi/{name}.csv", index=False)
        print(f"Saved powerbi/{name}.csv ({len(table)} rows)")


if __name__ == "__main__":
    main()
