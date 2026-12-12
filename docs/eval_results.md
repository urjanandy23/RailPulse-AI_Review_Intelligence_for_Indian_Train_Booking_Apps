# Evaluation results

How often does Gemini (`gemini-3.5-flash-lite`) put a review in the right journey stage?

**Method: model-assisted labelling with human adjudication.** A second, independent model (`openai/gpt-oss-120b`) labelled the same 100 reviews (25 per app) without seeing Gemini's labels. Where the two agreed, that label became the reference. Where they disagreed, a human chose the label without knowing which model had given which. This is not fully manual labelling: nobody checked the 86 agreed reviews by hand.

## Overall

| Measure | Result |
|---|---|
| **Gemini's accuracy** | **94 of 100 (94%)** |
| Accuracy on reviews that are not pure praise | 48 of 52 (92%) |
| Models agreed | 86 of 100 |
| Disagreements settled by a human | 14 |

**Read the 94% as an upper estimate.** Gemini counts as right on all 86 agreed reviews, so the score could not have been lower than 86%. If both models made the same mistake, it was not caught. The sample is also small: from sampling error alone, the 95% confidence interval is about 88% to 97%.

## The 14 human decisions

| Sided with | Decisions |
|---|---|
| Gemini | 8 |
| The judge | 6 |
| Neither | 0 |

## Accuracy per category

"Reviews" is how many of the 100 have that reference label; "correct" is how many of those Gemini also gave that label.

| Journey stage | Reviews | Correct | Accuracy |
|---|---|---|---|
| praise_only | 48 | 46 | 96% |
| app_performance_and_bugs | 18 | 17 | 94% |
| booking_and_payment | 12 | 12 | 100% |
| live_train_status | 7 | 7 | 100% |
| cancellation_and_refund | 5 | 4 | 80% |
| other | 4 | 2 | 50% |
| waitlist_and_confirmation | 3 | 3 | 100% |
| ads_and_upselling | 1 | 1 | 100% |
| customer_support | 1 | 1 | 100% |
| search_and_discovery | 1 | 1 | 100% |
| **Total** | **100** | **94** | **94%** |

Six categories have 5 reviews or fewer, so their percentages say very little.

## Accuracy per app

| App | Correct | Accuracy |
|---|---|---|
| IRCTC Rail Connect | 24 of 25 | 96% |
| RailYatri | 24 of 25 | 96% |
| Where is my Train | 24 of 25 | 96% |
| ixigo Trains | 22 of 25 | 88% |

## Confusion matrix

Each row is a reference label and each column is Gemini's label. Numbers on the diagonal are correct.

![Confusion matrix](confusion_matrix.png)

The 6 errors are spread out: no pair of categories was confused more than once.

## Five example errors

The reasons are my interpretation; the model does not explain its choices.

| Review | Gemini | Reference | Likely reason |
|---|---|---|---|
| "…"2x or 3x return" feature on waitlisted tickets… They just take extra charges and refuse to refund them." (ixigo Trains) | waitlist_and_confirmation | cancellation_and_refund | The review mentions waitlisted tickets, but the actual complaint is the refused refund. |
| "very fast pnr current status" (RailYatri) | waitlist_and_confirmation | praise_only | It matched on the topic (PNR status) and missed that the review is only praise. |
| "We are facing heavy load...This is the slogan" (IRCTC Rail Connect) | booking_and_payment | app_performance_and_bugs | "Heavy load" errors usually appear while booking, so it chose booking instead of the server problem. |
| "janashatabdi journy very happy 😊 12074" (ixigo Trains) | other | praise_only | The praise is for a train journey, not clearly for the app, so it looked off-topic. |
| "good job, but something is improved." (ixigo Trains) | app_performance_and_bugs | other | The request is too vague to place, and it guessed a category instead of using `other`. |

## Insight: a missing category

Settling the disagreements showed that the category list has **no place for feature requests or design suggestions**. For example, "night mode feature aana chahie" ("there should be a night mode feature") is not a bug, but the closest choices were `app_performance_and_bugs` (Gemini) and `other` (the judge). Such reviews are forced into `other` or a category that doesn't fit. The categories were not changed for this version; adding a `feature_request` category and re-tagging is listed as a next step.
