# My Remaining Capstone Work

This guide starts from the current repository state after W07 was merged into `main`. It lists only the work that remains. Do not repeat W01 through W07.

## Current status

The following required assignment notebooks are complete and contain executed outputs:

- `work/notebooks/w01_research_question.ipynb`
- `work/notebooks/w02_ml_task_framing.ipynb`
- `work/notebooks/w03_data_contract.ipynb`
- `work/notebooks/w04_baseline_score.ipynb`
- `work/notebooks/w05_model.ipynb`
- `work/notebooks/w06_validation_audit.ipynb`
- `work/notebooks/w07_action_playbook.ipynb`

The following notebooks are optional and do not need to be completed for the capstone:

- `work/notebooks/w03_feature_leakage_check.ipynb`
- `work/notebooks/w04_signal_audit.ipynb`

Steps 1 and 2 are complete: `work/notebooks/capstone.ipynb` contains the integrated analysis and has been executed from a fresh kernel with saved outputs. Step 3 is complete in [the Markdown report](../work/capstone_report.md). Step 4 is the public research page.

## Primary capstone result: March warehouse

The completed notebook uses W03's pinned March warehouse contract: March 1-12 features and March 16-27 click outcomes. It fits on 1,839 pages from 16 clients and evaluates 1,049 pages from six separate clients.

| Warehouse ranking | ROC AUC | Precision@50 | Declining pages in top 50 |
|---|---:|---:|---:|
| Earlier momentum rule | 0.527 | 0.560 | 28 |
| Logistic regression | 0.571 | 0.440 | 22 |
| Random review expectation | 0.500 | 0.387 | 19.4 on average |

The simple rule performs better at the chosen 50-page budget. Logistic regression has higher overall AUC but does not improve the primary metric. This is a reused March development cohort, not a later-month or blind deployment test. Training outcomes from other clients were also collected in March.

The main receipt is `work/outputs/capstone_metrics.json`. Paper figures are `work/figures/capstone_warehouse_precision.png` and `work/figures/capstone_starter_comparison.png`. The local queue is `work/outputs/capstone_review_queue.csv`, which remains ignored by Git.

## Supporting starter results, separate from the warehouse

W06 now reproduces the W05 logistic regression and audits a reduced version on the same 2,325 held-out pages. W07 uses that reduced logistic model. Read the results as separate comparisons:

| Ranking | ROC AUC | Precision@50 |
|---|---:|---:|
| W04 retrospective rule | 0.502 | 0.440 |
| W05 logistic regression, full features | 0.715 | 0.680 |
| W06/W07 logistic regression, reduced features | 0.694 | 0.220 |
| W07 blended action queue | 0.705 | 0.660 |

The held-out decline base rate is `0.391`. The full logistic model improves on the rule in this retrospective comparison. Removing overlapping performance features preserves some overall discrimination but weakens the top-50 risk ranking. The blended queue combines model risk with exposure and estimated effort; its Precision@50 is not the model-only Precision@50.

The rule, full model and blended queue use measurements overlapping the outcome period. These are development results on the starter snapshot, not proof of future prediction or refresh benefit. Remaining metadata also lacks historical versions. Do not claim a threefold lift or an untouched test.

Sources: `work/outputs/w05_model_metrics.json`, `work/outputs/w06_validation_metrics.json`, and `work/outputs/w07_action_playbook_metrics.json`. Run W06 before W07; W07 checks its data, split, features and computed model metrics against the W06 receipt.

## 1. Complete the capstone notebook

**Completed.** The instructions below describe the notebook's content. Do not redo the assignments.

Open `work/notebooks/capstone.ipynb` and fill its existing sections. Reuse verified results from the completed notebooks instead of rebuilding every assignment.

### Section 1: Question

Use W01 and W02 as the source.

State the question as:

> Which pages should a content team review first using public-safe signals available before the observed decline outcome?

Explain that:

- The lane is Refresh / Content Opportunity Scoring.
- One row represents one pseudonymized content page.
- The output is a ranked human-review queue.
- A content strategist or SEO reviewer decides whether to refresh, rewrite, test metadata, protect, or monitor a page.
- A false positive wastes editorial time; a false negative may miss a deteriorating page.

### Section 2: Data

Use W03 for the warehouse contract and W05-W07 for the starter snapshot experiments. These are different datasets and targets: W03 measures later click decline in March; W05-W07 classify the starter's impression-decline proxy. The capstone now implements the integrated warehouse analysis. Report its metrics as the main experiment and label W07 results as supporting starter evidence.

Document:

- FlyRank internship warehouse release
- Tables used by the final analysis
- Feature and outcome windows
- Unit of analysis
- Eligibility and volume thresholds
- Missing-value treatment
- Excluded fields
- Public-safety rules

Explicitly state that client identifiers support grouping and splitting only. Do not expose client names, domains, URLs, private queries, raw exports, or credentials.

### Section 3: Methodology

Use W04, W05, and W06 as the sources.

Describe:

- The transparent rule baseline
- Final model and exact feature list
- Target or proxy definition
- Grouped client validation
- Random seed `42`
- Train-only preprocessing
- Leakage checks
- Reason for using Precision@50 and ROC AUC

Do not describe the model as causal. It estimates observed decline risk and supports investigation.

### Section 4: Results

Use the committed metrics files and the executed outputs in W05 through W07.

At minimum, report this comparison:

Use the primary warehouse comparison above, then optionally include the four starter rankings as audit history. The warehouse base rate is `0.387` and queue size is `1,049`; the starter values are `0.391` and `2,325`. Keep the datasets and targets separate. Do not reuse the reference model's `0.740` Precision@50 as your own result.

### Section 5: Limitations

Include all of these:

- Cross-sectional or limited-window evidence
- No causal estimate of refresh impact
- Reduced model's weak top-50 ranking despite overall ROC AUC above 0.5
- Proxy outcome rather than measured refresh benefit
- Possible history-depth and missingness differences across clients
- Human review required before any content action

### Section 6: Ranked recommendations

Use W07 and `work/outputs/w07_action_playbook_metrics.json`.

For the main warehouse recommendations, use the capstone queue: 541 pages receive traffic/measurement review suggestions and 508 receive demand/monitoring suggestions. These actions use earlier measurements and require human review. The W07 categories below are supporting starter results only.

Report the action categories:

| Action | Count |
|---|---:|
| Monitor | 1,162 |
| Test title and description | 473 |
| Rewrite or reposition | 268 |
| Protect and refresh | 421 |
| Refresh and expand | 1 |

Explain that these are review suggestions with reason codes, not automatic editing instructions.

Do not publish `work/outputs/w07_ranked_action_queue.csv` as a downloadable public artifact unless it has been checked carefully for the public-data restrictions. Prefer aggregated counts and anonymous examples in the paper.

### Section 7: Paper artifacts

Reuse:

- `work/figures/w07_decay_by_refresh_recency.png`

Create at least one additional clear figure in the capstone notebook:

- Model Precision@50 versus held-out base rate

Show the full model, reduced model, blended queue, rule baseline and random-review expectation separately. Explain the window-overlap limits alongside the chart.

Every figure needs a title, labeled axes, and a one-sentence takeaway.

### Add the missing paper material

The current capstone skeleton does not provide separate cells for every final-paper section. Add markdown cells for:

- Five-sentence abstract
- Reproducibility
- Acknowledgments and data credit
- Five-minute demonstration outline
- Social-post version
- Three-sentence employer-facing summary

Write the abstract last, then place it at the beginning.

The acknowledgment must contain this linked credit:

> Built on the [FlyRank ML Internship dataset](https://flyrank.ai).

## 2. Run and verify the capstone notebook

**Completed.** All code cells executed successfully. A second deterministic fit matched the first, the receipt matched the displayed metrics, both charts rendered, and public outputs were checked for identifiers and credentials. Publication and Git submission remain separate steps.

After completing the notebook:

1. Restart the kernel.
2. Run every cell from top to bottom.
3. Confirm that all seven original code cells, plus any added code cells, execute successfully.
4. Confirm that reported numbers match the committed metrics files.
5. Confirm that all figures render.
6. Confirm that no credential or private field appears in source or output.
7. Save the executed notebook under `work/notebooks/capstone.ipynb`.

Do not mark the notebook self-check complete until this fresh run succeeds.

## 3. Write the capstone report

Copy:

```text
work/capstone_report_template.md
```

to:

```text
work/capstone_report.md
```

Fill all sections using the completed capstone notebook. The report must contain:

1. Title and five-sentence abstract
2. Introduction and problem statement
3. Data
4. Methodology
5. Results versus the baseline on the same split
6. Limitations and honest framing
7. Ranked recommendations
8. Reproducibility
9. Acknowledgments and linked data credit

Keep both improvements and failures visible, with the evaluation scope attached to each result.

## 4. Create the public research page

**Completed.** The [research page](index.html) contains all nine sections and the linked FlyRank data credit. The two chart files load from `docs/images/`, and the desktop and mobile previews pass.

Create:

```text
docs/index.html
```

Place public-paper images under:

```text
docs/images/
```

Use relative paths from `index.html` to every image. The page must present the same claims and numbers as the executed capstone notebook and `work/capstone_report.md`.

Before deployment, check that the page includes all nine required paper sections and the linked FlyRank data credit.

## 5. Deploy with GitHub Pages

After the completed capstone work is merged into `main` and pushed to GitHub:

1. Open the repository on GitHub.
2. Open **Settings**.
3. Open **Pages**.
4. Choose **Deploy from a branch**.
5. Select `main` and `/docs`.
6. Save and wait for the deployment.
7. Open the published URL in an incognito window.
8. Check the page on a mobile-sized screen.
9. Verify every image and repository link.

## 6. Record the deployed URL

Replace the placeholder in `submission/paper_url.txt` with exactly one line:

```text
https://your-username.github.io/your-repository/
```

Do not add a heading, comment, blank explanation, or second URL.

## 7. Final public-safety and submission check

- [x] `work/notebooks/capstone.ipynb` runs from a fresh kernel, top to bottom.
- [x] `work/capstone_report.md` exists and matches the notebook.
- [ ] Each reported result identifies its dataset, model or queue, features, split and matching metrics receipt.
- [ ] Starter assignment results and final warehouse results are clearly distinguished.
- [ ] The paper does not claim the model beat the baseline when the recorded result does not support that claim.
- [ ] Ranked recommendations are framed as human-review decision support.
- [ ] No client names, domains, URLs, raw queries, tokens, or raw exports are public.
- [ ] `docs/index.html` contains all nine required sections.
- [ ] The FlyRank acknowledgment links to `https://flyrank.ai`.
- [ ] The deployed page loads publicly in an incognito window.
- [ ] `submission/paper_url.txt` contains only the deployed paper URL.
- [ ] Repository checks and CI pass.

Submit the repository URL on the capstone card. Reviewers will find the public paper through `submission/paper_url.txt`.
