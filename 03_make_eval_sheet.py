"""
03_make_eval_sheet.py - Pick 100 tagged reviews (25 per app) for checking the AI's labels.

Input:  data/reviews_tagged.csv
Output: data/eval_sheet.csv  (eval_id, app, review_id, text; the AI's labels are left out)
Run:    python 03_make_eval_sheet.py   (then run 04_score_eval.py)
"""
import os

import pandas as pd

PER_APP = 25
SEED = 42
OUT = "data/eval_sheet.csv"


def main():
    # Never redraw a sample that may already have been judged; delete the file to draw a new one.
    if os.path.exists(OUT):
        print(f"{OUT} already exists, leaving it unchanged (delete it to draw a new sample)")
        return

    tagged = pd.read_csv("data/reviews_tagged.csv")
    # The same number per app, so each app's accuracy is measured on an equal footing.
    sheet = tagged.groupby("app").sample(n=PER_APP, random_state=SEED)
    # Shuffle so rows aren't grouped by app. The AI's labels are left out so they can't influence the judge.
    sheet = sheet.sample(frac=1, random_state=SEED).reset_index(drop=True)
    sheet.insert(0, "eval_id", range(1, len(sheet) + 1))
    sheet[["eval_id", "app", "review_id", "text"]].to_csv(OUT, index=False, encoding="utf-8-sig")

    print("Reviews per app:\n" + sheet["app"].value_counts().sort_index().to_string())
    print(f"\nSaved {len(sheet)} rows to {OUT}. Next: run 04_score_eval.py.")


if __name__ == "__main__":
    main()
