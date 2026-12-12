"""
06_refund_deep_dive.py - Split the refund reviews of ixigo Trains and RailYatri into sub-reasons.

Input:  data/reviews_tagged.csv, data/pain_point_themes.csv, .env (GEMINI_API_KEY, only needed for the first run)
Output: data/refund_subreasons.csv      (one row per review, made by Gemini and then reused)
        powerbi/refund_subreasons.csv   (counts only: no review text or IDs)
Run:    python 06_refund_deep_dive.py   (after 05_analyse.py)
"""
import json
import os

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"  # the same model as the main tagging
BATCH_SIZE = 20
LABELS = "data/refund_subreasons.csv"
THEME = "Refund issues and restricted coupons"
APPS = ["ixigo Trains", "RailYatri"]
REASONS = ["addon_terms", "coupon_limits", "refund_late", "refund_denied", "other"]
PROMPT = """You sort refund complaints about Indian train apps by reason. Reviews may be in English, Hindi or Hinglish.

Reasons:
- addon_terms: a paid add-on (3X/2X refund, Assured, Alternate Travel Plan, Trip Guarantee, Free Cancellation) paid out
  less than the user expected, or in another form: 1X or 2X instead of 3X, coupon instead of money, add-on fee not
  returned, unclear terms. Also use it for a complaint that names an add-on as false or useless without saying why.
- coupon_limits: a coupon, voucher, wallet balance or cashback expired or is hard to use: 7-day validity, distance,
  tatkal, same passenger, single use, cannot be claimed.
- refund_late: money owed for a ticket, booking or failed payment has not arrived, is slow, or is shown as done but is
  not in the bank. Use it when the user says they simply did not get their refund and gives no rule as the cause.
- refund_denied: the app gave zero or a reduced refund because of a rule or deduction, not an add-on: RAC ticket, partly
  confirmed ticket, cancellation charges, no option to claim. A refund refused because part of an add-on ticket was
  confirmed also belongs here.
- other: none of these, or too vague to tell.

For every review give "main" (the one reason the review is mostly about) and "also" (a list of any other reasons it
clearly mentions, often empty). Return only JSON: {"results": [{"id": 1, "main": "refund_late", "also": []}]}"""


def label_reviews(df):
    load_dotenv()
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    rows = []
    for begin in range(0, len(df), BATCH_SIZE):
        batch = df.iloc[begin:begin + BATCH_SIZE]
        reviews = [{"id": i, "text": text} for i, text in enumerate(batch["text"])]
        response = client.models.generate_content(
            model=MODEL, contents=json.dumps(reviews, ensure_ascii=False),
            config=types.GenerateContentConfig(system_instruction=PROMPT, temperature=0,
                                               thinking_config=types.ThinkingConfig(thinking_level="minimal"),
                                               response_mime_type="application/json"))
        answers = {a["id"]: a for a in json.loads(response.text)["results"]}
        for i, review_id in enumerate(batch["review_id"]):
            also = [r for r in answers[i]["also"] if r != answers[i]["main"]]
            assert {answers[i]["main"], *also} <= set(REASONS), answers[i]
            rows.append({"review_id": review_id, "main_reason": answers[i]["main"], "also": "|".join(also)})
        print(f"  {len(rows)}/{len(df)} labelled")
    pd.DataFrame(rows).to_csv(LABELS, index=False)


def main():
    df = pd.read_csv("data/reviews_tagged.csv").merge(pd.read_csv("data/pain_point_themes.csv"), on="pain_point")
    df = df[(df["theme"] == THEME) & df["app"].isin(APPS)]
    if not os.path.exists(LABELS):
        label_reviews(df)
    df = df.merge(pd.read_csv(LABELS, keep_default_na=False), on="review_id", validate="one_to_one")

    table = []
    for app in APPS:
        reviews = df[df["app"] == app]
        for reason in REASONS:
            main_reason = reviews["main_reason"] == reason
            mentioned = main_reason | reviews["also"].str.split("|").map(lambda also: reason in also)
            table.append({"app": app, "sub_reason": reason, "reviews": main_reason.sum(),
                          "pct_of_refund_reviews": round(main_reason.mean() * 100, 1),
                          "reviews_mentioning": mentioned.sum(),
                          "pct_mentioning": round(mentioned.mean() * 100, 1)})
    table = pd.DataFrame(table)
    table.to_csv("powerbi/refund_subreasons.csv", index=False)
    print(table.to_string(index=False))
    print(f"\nSaved powerbi/refund_subreasons.csv ({len(table)} rows, {len(df)} reviews)")


if __name__ == "__main__":
    main()
