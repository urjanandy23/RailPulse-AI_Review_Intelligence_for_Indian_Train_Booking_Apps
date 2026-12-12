"""
04_score_eval.py - Check Gemini's labels using a second model as judge, with a human settling disagreements.

Input:  data/eval_sheet.csv, data/reviews_tagged.csv, tagging_prompt.txt, .env (GROQ_API_KEY)
Output: data/judge_labels.csv  (the judge model's labels)
        data/label_tool.html   (page for settling the disagreements; downloads adjudicated_labels.csv)
        docs/confusion_matrix.png, and the scores printed on screen (written up in docs/eval_results.md)
Run:    python 04_score_eval.py
        Then open data/label_tool.html, settle every disagreement, move adjudicated_labels.csv into data/,
        and run this script again to get the scores.
"""
import json
import os
import random
import sys

import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

JUDGE_MODEL = "openai/gpt-oss-120b"  # a different, larger model than the one that did the tagging
BATCH_SIZE = 20
SEED = 42

HTML = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Settle disagreements</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 900px; margin: 24px auto; padding: 0 16px; color: #222; }
  #meta { color: #666; font-size: 18px; }
  #text { font-size: 26px; line-height: 1.4; margin: 16px 0 24px; white-space: pre-wrap; }
  button { display: block; width: 100%; font-size: 18px; padding: 12px; margin: 10px 0; text-align: left;
           border: 2px solid #ccc; border-radius: 8px; background: #fff; cursor: pointer; }
  button:hover { border-color: #333; }
  button.chosen { border-color: #1a73e8; background: #e8f0fe; }
  small { display: block; color: #666; margin-top: 4px; }
</style></head><body>
<div id="meta"></div><div id="text"></div><div id="buttons"></div><button id="back">&larr; Back</button>
<script>
const REVIEWS = __REVIEWS__, STAGES = __STAGES__, KEYS = "1234567890", STORE = "railpulse_adjudication";
const labels = JSON.parse(localStorage.getItem(STORE) || "{}");
let i = REVIEWS.findIndex(r => !labels[r.eval_id]), showAll = false, actions = [];
if (i < 0) i = REVIEWS.length;

function addButton(title, note, action, chosen) {
  const b = document.createElement("button");
  b.innerHTML = `<b>${KEYS[actions.length]}. ${title}</b><small>${note}</small>`;
  b.className = chosen ? "chosen" : "";
  b.onclick = action;
  actions.push(action);
  document.getElementById("buttons").appendChild(b);
}

function choose(name) {
  labels[REVIEWS[i].eval_id] = name;
  localStorage.setItem(STORE, JSON.stringify(labels));
  i++; showAll = false; show();
}

function show() {
  actions = [];
  document.getElementById("buttons").innerHTML = "";
  if (i >= REVIEWS.length) {
    document.getElementById("meta").textContent = `All ${REVIEWS.length} settled`;
    document.getElementById("text").textContent = "Download your answers, or go Back to change one.";
    addButton("Download labels", "Saves adjudicated_labels.csv", download);
    return;
  }
  const r = REVIEWS[i], names = showAll ? Object.keys(STAGES) : r.options;
  document.getElementById("meta").textContent = `Review ${i + 1} of ${REVIEWS.length} · ${r.app}`;
  document.getElementById("text").textContent = r.text;
  names.forEach(n => addButton(n, STAGES[n], () => choose(n), labels[r.eval_id] === n));
  if (!showAll) addButton("Neither", "Show all 10 categories", () => { showAll = true; show(); },
                          labels[r.eval_id] && !r.options.includes(labels[r.eval_id]));
}

function download() {
  const rows = REVIEWS.map(r => `${r.eval_id},${labels[r.eval_id]}`);
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob(["eval_id,my_journey_stage\\n" + rows.join("\\n") + "\\n"]));
  a.download = "adjudicated_labels.csv";
  a.click();
}

document.getElementById("back").onclick = () => { if (showAll) showAll = false; else if (i > 0) i--; show(); };
document.addEventListener("keydown", e => { const a = actions[KEYS.indexOf(e.key)]; if (a && !e.repeat) a(); });
show();
</script></body></html>
"""


def run_judge(sheet, prompt, stages):
    # The judge gets the same prompt and batch size as Gemini, and only the review text: never Gemini's labels.
    load_dotenv()
    client = Groq(api_key=os.environ["GROQ_API_KEY"], max_retries=5)  # the SDK waits and retries on 429
    labels, tokens = {}, 0
    for begin in range(0, len(sheet), BATCH_SIZE):
        batch = sheet.iloc[begin:begin + BATCH_SIZE]
        reviews = [{"id": i + 1, "text": text} for i, text in enumerate(batch["text"])]
        response = client.chat.completions.create(
            model=JUDGE_MODEL, temperature=0, response_format={"type": "json_object"},
            messages=[{"role": "system", "content": prompt},
                      {"role": "user", "content": json.dumps(reviews, ensure_ascii=False)}])
        tokens += response.usage.total_tokens
        for item in json.loads(response.choices[0].message.content)["results"]:
            if item["journey_stage"] in stages:
                labels[batch["eval_id"].iloc[item["id"] - 1]] = item["journey_stage"]
        print(f"  judged {len(labels)}/{len(sheet)}")
    assert len(labels) == len(sheet), "The judge skipped some reviews; run the script again."
    pd.DataFrame(labels.items(), columns=["eval_id", "judge_stage"]).to_csv("data/judge_labels.csv", index=False)
    print(f"Saved data/judge_labels.csv ({JUDGE_MODEL}, {tokens} tokens)")


def make_page(disputed, stages):
    random.seed(SEED)
    reviews = []
    for r in disputed.itertuples():
        options = [r.journey_stage, r.judge_stage]
        random.shuffle(options)  # random order, so the position doesn't reveal which model chose which label
        reviews.append({"eval_id": r.eval_id, "app": r.app, "text": r.text, "options": options})
    # "</" is escaped so a review containing "</script>" can't break the page.
    page = HTML.replace("__STAGES__", json.dumps(stages)).replace(
        "__REVIEWS__", json.dumps(reviews, ensure_ascii=False).replace("</", "<\\/"))
    with open("data/label_tool.html", "w", encoding="utf-8") as f:
        f.write(page)


def score(df, stages):
    df = df.merge(pd.read_csv("data/adjudicated_labels.csv"), on="eval_id", how="left")
    agreed = df["journey_stage"] == df["judge_stage"]
    df["reference"] = df["judge_stage"].where(agreed, df["my_journey_stage"])
    assert df["reference"].notna().all(), "Some disagreements have no decision in data/adjudicated_labels.csv"
    df["correct"] = df["journey_stage"] == df["reference"]

    human = df[~agreed]
    print(f"Human sided with Gemini {human['correct'].sum()}, with the judge "
          f"{(human['reference'] == human['judge_stage']).sum()}, of {len(human)} decisions")
    print(f"\nGemini accuracy: {df['correct'].sum()}/{len(df)} = {df['correct'].mean():.0%}")
    for column in ["reference", "app"]:
        print("\n" + df.groupby(column)["correct"].agg(reviews="size", correct="sum", accuracy="mean").to_string())
    print("\nErrors:")
    for r in df[~df["correct"]].itertuples():
        print(f"- [{r.eval_id}] {r.app}: {r.text!r}\n    Gemini: {r.journey_stage}, reference: {r.reference}")

    names = list(stages)
    matrix = pd.crosstab(df["reference"], df["journey_stage"]).reindex(index=names, columns=names, fill_value=0)
    assert matrix.to_numpy().sum() == len(df)
    plt.figure(figsize=(9, 8))
    plt.imshow(matrix, cmap="Blues")
    for y in range(len(names)):
        for x in range(len(names)):
            n = matrix.iloc[y, x]
            if n:
                plt.text(x, y, n, ha="center", va="center", color="white" if n > matrix.to_numpy().max() / 2 else "black")
    plt.xticks(range(len(names)), names, rotation=45, ha="right")
    plt.yticks(range(len(names)), names)
    plt.xlabel("Gemini's label")
    plt.ylabel("Reference label")
    plt.title(f"Gemini vs reference labels ({len(df)} reviews)")
    plt.tight_layout()
    plt.savefig("docs/confusion_matrix.png", dpi=150)
    print("\nSaved docs/confusion_matrix.png")


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # reviews contain emoji, which Windows can't write to a file by default
    prompt = open("tagging_prompt.txt", encoding="utf-8").read()
    # Stage names and definitions come from the prompt, so the page shows the same wording the models saw.
    stage_lines = prompt.split("JOURNEY STAGES")[1].split("RULES")[0].strip().splitlines()
    stages = dict(line[2:].split(": ", 1) for line in stage_lines)

    sheet = pd.read_csv("data/eval_sheet.csv", encoding="utf-8-sig")[["eval_id", "app", "review_id", "text"]]
    if not os.path.exists("data/judge_labels.csv"):
        run_judge(sheet, prompt, stages)

    gemini = pd.read_csv("data/reviews_tagged.csv")[["review_id", "journey_stage"]]
    df = sheet.merge(gemini, on="review_id").merge(pd.read_csv("data/judge_labels.csv"), on="eval_id")
    disputed = df[df["journey_stage"] != df["judge_stage"]]
    print(f"Gemini and the judge agree on {len(df) - len(disputed)} of {len(df)}; {len(disputed)} to settle by hand")
    if os.path.exists("data/adjudicated_labels.csv"):
        score(df, stages)
    else:
        make_page(disputed, stages)
        print("Saved data/label_tool.html")


if __name__ == "__main__":
    main()
