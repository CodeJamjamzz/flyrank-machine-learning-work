# Which pages should a content team review before later click decline?

- **Author** Jamiel Kyne R. Pinca
- **Lane** Refresh / Content Opportunity Scoring
- **Date** December 14, 2026

## 0. Abstract

Can earlier search measurements help a content team choose which pages to review for later click decline? I analyzed 2,888 eligible pages from the March 2026 FlyRank warehouse, using March 1–12 search measurements and March 16–27 click outcomes. I compared logistic regression with a simple rule based on earlier click changes on the same 1,049 pages from six held-out clients. Among the first 50 pages in each ranking, 28 later declined under the rule versus 22 under logistic regression, although logistic regression had higher ROC AUC. The results favor the rule for a 50-page manual review on this March cohort and leave later-month performance and the effect of refreshing content open.

## 1. Introduction and problem statement

A content strategist with time to investigate 50 pages needs a way to choose where to start. This study asks whether pages showing signs of risk in earlier search data can be ranked for review before a later click-decline window. Each scored item is one pseudonymized page for one client.

A false positive uses a review slot on a page that did not meet the later decline threshold. A false negative leaves a declining page outside the review queue. The ranking helps reviewers decide where to check tracking, search demand and content quality before deciding whether to act.

## 2. Data

The primary analysis uses the March 2026 partition of `fact_content_daily_performance` and the tracking-start field in `dim_clients` from the FlyRank internship warehouse, release v20260703, pinned to revision `50cbf7c3909d07be4d1b5906b4d09e882e5acbf2`. The March partition contains 9,841,378 daily observations. Of those, 3,611,061 passed the search-availability and validity checks. A total of 64,356 pages had complete usable observations in both windows, and 2,888 pages from 22 clients also passed the earlier traffic thresholds.

### When I measured clicks and which pages I included

| Step | Dates in 2026 | What happened |
|---|---|---|
| Use earlier search data | March 1–12 | Use clicks and other search measurements from these days to rank pages. |
| Allow for reporting delays | March 13–15 | Leave a three-day gap in case search reports take time to arrive. |
| Set the review date | March 16 | Use this as the date when a team would need the ranked list. |
| Check what happened later | March 16–27 | Compare these clicks with March 1–12 to see which pages received at least 20% fewer clicks. |

I included pages with usable search data on all 12 days of each period, at least 20 clicks in the earlier period and at least one appearance in search results during that same period. To check whether the daily data was usable, I looked at whether search data was available, when tracking began and whether the click and search appearance counts were valid. I treated invalid or unavailable search positions as missing.

I used coded page and client IDs to match records and keep clients separate between training and testing. The model used search measurements as inputs. I excluded raw search queries, URLs, page text and existing product flags from the analysis and report. [Detailed data checks in W03](notebooks/w03_data_contract.ipynb)

## 3. Methodology

### Baseline

The earlier momentum rule ranks the sharpest click drops first. It compares clicks on March 7–12 with clicks on March 1–6 and divides the difference by the earlier count, with a minimum denominator of one. Lower change means higher review priority. The rule uses the same earlier window and evaluated pages as the model. Random review is a second reference, with an expected Precision@50 equal to the held-out decline rate.

### Model and target

A page received a decline label if its March 16–27 clicks were at most 80% of its March 1–12 clicks. Logistic regression used five earlier features: total impressions, total clicks, click-through rate, impression-weighted average position and the click change used by the baseline. The notebook log-transforms impression and click counts and fits median imputation, missingness indicators and scaling on training pages only. Logistic regression uses `C=1.0` and a maximum of 3,000 iterations.

### Validation and leakage checks

A client-grouped split with seed 42 assigned 1,839 pages from 16 clients to training and 1,049 pages from six different clients to evaluation. The notebook checks client separation, excludes later clicks and the decline label from inputs, and applies both rankings to the same evaluation rows. The notebook sorts pages by coded client ID and page ID before splitting and uses that order to break ranking ties. The main metric, Precision@50, measures the share of each ranking’s first 50 pages that later declined. ROC AUC compares declining and non-declining pages across the full ranking, and average precision provides a further check on ranking performance.

## 4. Results versus the baseline

### March warehouse evaluation

| Ranking | ROC AUC | Average precision | Precision@50 | Declining pages in first 50 |
|---|---:|---:|---:|---:|
| Earlier momentum rule | 0.527 | 0.425 | 0.560 | 28 |
| Logistic regression | 0.571 | 0.439 | 0.440 | 22 |
| Random review expectation | 0.500 | 0.387 | 0.387 | 19.4 on average |

The rule found six more declining pages than logistic regression at the 50-page budget. Logistic regression had higher ROC AUC and average precision. It also found 49 declines within the first 100 pages, compared with 45 for the rule. These results describe different review budgets within the same March evaluation. [Warehouse metrics](outputs/capstone_metrics.json)

![Precision by review budget for the warehouse model, rule and random review](figures/capstone_warehouse_precision.png)

*Figure 1. The earlier momentum rule identifies more later-declining pages at the 50-page review budget.*

The model selected 28 pages that did not meet the decline threshold and left 384 declining pages outside its first 50. Among standardized inputs, earlier clicks, impressions and click-through rate had the three largest absolute coefficients. These weights describe the fitted model’s use of related measurements. Earlier clicks also define the label’s comparison level, so the relationship can partly reflect how decline was defined.

### Supporting starter evaluation

The earlier assignments tested a different outcome, recorded impression decline, on a separate starter dataset. The methods below share a 2,325-page starter holdout with a decline base rate of 0.391.

| Starter ranking | ROC AUC | Precision@50 |
|---|---:|---:|
| W04 fixed rule | 0.502 | 0.440 |
| W05 full logistic regression | 0.715 | 0.680 |
| W06 reduced logistic regression | 0.694 | 0.220 |
| W07 blended action queue | 0.705 | 0.660 |

The full model scored higher than the rule on the starter holdout. Removing overlapping measurements reduced top-50 precision from 0.680 to 0.220. The blended queue combined model risk with visibility and review effort and reached 0.660. The full model and blended queue used measurements overlapping the label window, which limits their interpretation to retrospective comparisons. [W05 model metrics](outputs/w05_model_metrics.json) · [W06 audit metrics](outputs/w06_validation_metrics.json) · [W07 playbook metrics](outputs/w07_action_playbook_metrics.json)

![Starter Precision at 50 for the rule, full model, reduced model and blended queue](figures/capstone_starter_comparison.png)

*Figure 2. The reduced starter model found fewer declines at the top of its list after overlapping features were removed.*

## 5. Limitations and honest framing

This is a retrospective comparison using a March development cohort previously examined in W03. Within each page, features precede the outcome. The training labels from other clients also come from March, so they would have been unavailable at a live March 16 decision. The evaluation measures transfer to held-out clients in that month. Later-month performance remains unknown.

The 12-day windows differ in weekday mix, and the three-day reporting buffer is an assumption. Demand, seasonality and measurement changes may contribute to the observed decline. Requiring complete later observations can change which pages appear in the evaluation, and the traffic minimum limits coverage of newer or low-volume pages. The outcome measures observed click decline. Causal refresh effects and Google’s ranking mechanism are outside the study’s scope.

## 6. Ranked recommendations

For a 50-page review under the tested conditions, start with the earlier momentum rule. It found the most later-declining pages at that budget in this holdout. The notebook also produces an experimental queue of 1,049 pages ordered by the model’s risk score, with the following actions based on earlier data.

| Earlier signal | Suggested manual action | Pages in the model queue |
|---|---|---:|
| Clicks fell between the two halves of the feature window | Check traffic and measurement coverage | 541 |
| Clicks stayed level or rose | Review demand and monitor | 508 |

The queue also flags exposure at or above the training median for review context. An editor should check data coverage, search intent, seasonal changes and content quality, then record whether to accept, modify, defer or reject the suggestion. Review findings should determine whether a refresh, rewrite or metadata test makes sense.

## 7. Reproducibility

Run the [capstone notebook](notebooks/capstone.ipynb) from the repository root with Python 3.13 and the dependencies in [requirements-notebooks.txt](../requirements-notebooks.txt). The recorded run used Python 3.13.6, DuckDB 1.5.5, pandas 3.0.6, NumPy 2.5.3 and scikit-learn 1.9.1. For a run without a local cache, request warehouse access and make a Hugging Face Read token available through `HF_TOKEN` or the Git-ignored `.env` file. The notebook reuses the W03 preparation logic and reads the pinned March partition. Keep the cache and row-level queue local.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-notebooks.txt
.venv/Scripts/python.exe -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600 --ExecutePreprocessor.kernel_name=python3 work/notebooks/capstone.ipynb
```

The capstone uses the saved starter summaries as supporting inputs. To regenerate those, run [W05](notebooks/w05_model.ipynb), [W06](notebooks/w06_validation_audit.ipynb) and [W07](notebooks/w07_action_playbook.ipynb) in that order. The capstone receipt records the pinned revision, windows, settings, split fingerprint and aggregate results. [Project repository](https://github.com/CodeJamjamzz/flyrank-machine-learning-work) · [Capstone metrics receipt](outputs/capstone_metrics.json)

## 8. Acknowledgments and data credit

Built on the [FlyRank ML Internship dataset](https://flyrank.ai). The internship assignments informed the data contract, baseline comparison, leakage audit and human-review process. [Data use rules](../DATA_USE.md)
