"""
02_tag.py - Tag each sampled review with a journey stage, sentiment and pain point using Google's Gemini API.

Input:  data/reviews_sample.csv, tagging_prompt.txt, .env (GEMINI_API_KEY)
Output: data/tag_cache_gemini.jsonl  (one line per tagged review, written as we go)
        data/reviews_tagged.csv  (the sample + journey_stage, sentiment, pain_point)
Run:    python 02_tag.py   (safe to stop and re-run: reviews already in the cache are skipped)
"""
import json
import os
import time

import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

MODEL = "gemini-3.5-flash-lite"
BATCH_SIZE = 20
MAX_PASSES = 3
CACHE = "data/tag_cache_gemini.jsonl"
STAGES = {"search_and_discovery", "booking_and_payment", "waitlist_and_confirmation", "cancellation_and_refund",
          "live_train_status", "app_performance_and_bugs", "customer_support", "ads_and_upselling",
          "praise_only", "other"}
SENTIMENTS = {"positive", "neutral", "negative"}


def load_cache():
    if not os.path.exists(CACHE):
        return {}
    with open(CACHE, encoding="utf-8") as f:
        return {row["review_id"]: row for row in map(json.loads, f)}


def ask_model(client, prompt, texts, stats):
    # Short ids (1..20) instead of long review IDs save tokens and are easier for the model to copy back.
    reviews = [{"id": i + 1, "text": text} for i, text in enumerate(texts)]
    for attempt in range(6):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=json.dumps(reviews, ensure_ascii=False),
                config=types.GenerateContentConfig(
                    system_instruction=prompt,
                    temperature=0,  # always pick the most likely label, so re-runs give the same tags
                    # Thinking tokens are billed as output; tagging doesn't need more than the minimum.
                    thinking_config=types.ThinkingConfig(thinking_level="minimal"),
                    response_mime_type="application/json",
                ),
            )
            return json.loads(response.text).get("results", [])
        except (errors.ClientError, errors.ServerError) as e:
            # 429 = per-minute quota used up; 503 = Google's servers briefly overloaded. Both clear after a short wait.
            if e.code not in (429, 503):
                raise
            # A daily quota won't refill by waiting minutes, so stop at once; re-running later resumes from the cache.
            if "PerDay" in str(e):
                raise RuntimeError(f"Daily limit reached: {e}")
            wait = 10 * 2 ** attempt  # 10s, 20s, 40s ... gives the per-minute quota time to refill
            stats[e.code] += 1
            print(f"  {e.code} error, waiting {wait}s: {e.message}")
            time.sleep(wait)
        except json.JSONDecodeError:
            stats["invalid_json"] += 1
            return []  # the batch's reviews stay untagged and are retried in the next pass
    raise RuntimeError("Still getting 429/503 after 6 tries. Re-run later; finished reviews are cached.")


def is_valid(item, n):
    return (isinstance(item.get("id"), int) and 1 <= item["id"] <= n
            and item.get("journey_stage") in STAGES and item.get("sentiment") in SENTIMENTS
            and isinstance(item.get("pain_point"), str) and item["pain_point"].strip() != "")


def main():
    start = time.time()
    load_dotenv()
    # The SDK's own silent retries are switched off so every 429 goes through our backoff and gets counted.
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"],
                          http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1)))
    prompt = open("tagging_prompt.txt", encoding="utf-8").read()
    sample = pd.read_csv("data/reviews_sample.csv")
    cache = load_cache()
    from_cache = sample["review_id"].isin(cache).sum()
    print(f"{len(sample)} reviews in the sample, {from_cache} already tagged in {CACHE}")

    stats = {429: 0, 503: 0, "invalid_json": 0}
    retried = set()
    with open(CACHE, "a", encoding="utf-8") as f:
        # A review whose answer was missing or invalid is simply tried again in the next pass.
        for pass_no in range(1, MAX_PASSES + 1):
            todo = sample[~sample["review_id"].isin(cache)]
            if todo.empty:
                break
            if pass_no > 1:
                retried.update(todo["review_id"])
            print(f"Pass {pass_no}: {len(todo)} reviews to tag in batches of {BATCH_SIZE}")
            for n, begin in enumerate(range(0, len(todo), BATCH_SIZE), start=1):
                batch = todo.iloc[begin:begin + BATCH_SIZE]
                ids = list(batch["review_id"])
                for item in ask_model(client, prompt, batch["text"], stats):
                    if is_valid(item, len(ids)) and ids[item["id"] - 1] not in cache:
                        row = {"review_id": ids[item["id"] - 1], "journey_stage": item["journey_stage"],
                               "sentiment": item["sentiment"], "pain_point": item["pain_point"].strip().lower()}
                        cache[row["review_id"]] = row
                        f.write(json.dumps(row, ensure_ascii=False) + "\n")
                f.flush()  # save after every batch so a crash loses at most one batch
                if n % 25 == 0:
                    print(f"  {begin + len(batch)}/{len(todo)} sent, {sample['review_id'].isin(cache).sum()} tagged")

    tags = pd.DataFrame(list(cache.values()), columns=["review_id", "journey_stage", "sentiment", "pain_point"])
    tagged = sample.merge(tags, on="review_id", how="left")
    tagged.to_csv("data/reviews_tagged.csv", index=False)

    failed = tagged["journey_stage"].isna().sum()
    pain = tagged["pain_point"].dropna()
    words = pain[pain != "none"].str.split().str.len()
    print(f"\nTagged: {len(tagged) - failed} of {len(tagged)} ({from_cache} from cache, "
          f"{len(tagged) - failed - from_cache} this run)")
    print(f"Failed (no valid tag after {MAX_PASSES} passes): {failed}")
    print(f"Retried (needed more than one pass): {len(retried)}")
    print(f"429 waits: {stats[429]}, 503 waits: {stats[503]}, batches with invalid JSON: {stats['invalid_json']}")
    print(f"Pain points outside 3-6 words (excluding 'none'): {((words < 3) | (words > 6)).sum()}")
    print("\nJourney stage counts:\n" + tagged["journey_stage"].value_counts().to_string())
    print(f"\nDone in {time.time() - start:.0f}s. Saved data/reviews_tagged.csv ({len(tagged)} rows)")


if __name__ == "__main__":
    main()
