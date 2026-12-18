# Credit risk and loan portfolio analysis
**ShoulderU • Independent project • 6–8 hours • 31 December 2026**

You are a junior analyst at a fictional Canadian lender. The collections manager can review one borrower segment next week. Which segment should go first? Check whether delinquency worsened in Q4 and explain whether prioritizing the largest overdue balance would lead to the same decision as prioritizing the highest delinquency rate.

## Get started • 30 minutes

Extract the ZIP and open a terminal inside credit-risk. Use Python 3.12 and Java 17. On Windows PowerShell activate with `.venv\\Scripts\\Activate.ps1`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
git init -b main
git add .
git commit -m "Set up credit portfolio review"
git switch -c analysis/credit-review
```

The CSVs are included but ignored by Git. After a fresh clone run `python src/generate.py` before testing. Seed 41 recreates the inputs. Keep the generator unchanged. Work from the project root and commit each completed stage.

## Understand the data • 60 minutes

| CSV | One row | Checks |
|---|---|---|
| borrowers | One of 5,000 borrowers | Unique borrower_id, positive annual income, missing scores retained as Unknown |
| loans | One of 8,000 active loans | Unique loan_id, valid borrower, decimal annual interest rate, term in months |
| payments | One scheduled instalment, possibly repeated | 104,500 raw rows, 104,000 distinct instalments, 13 per loan |

All amounts are whole CAD. All loans remain active throughout 2026. The schedule starts in December 2025. Each instalment has at most one receipt allocated directly to it. Unpaid amounts carry forward without fees or reallocation. These simplifying assumptions apply only to this synthetic case.

Complete and run `python src/clean.py`. Remove exact duplicates, fail on conflicting IDs, check loan and due-date uniqueness and reconcile row counts. A blank payment date with zero paid is valid. Add tests for a partial payment and a late receipt.

## Define the snapshot

At each month-end include only instalments due by then. Subtract a receipt only when its payment date is on or before that cutoff. Sum unpaid amounts by loan. Days past due (DPD) equals calendar days since the oldest still-unpaid due date, or zero if current. A loan counts once at 30 DPD or more.

**Example** • A CAD 500 instalment due September 15 receives CAD 200 on October 5. At September 30 the balance is CAD 500 and DPD is 15. At October 31 the balance is CAD 300 and DPD is 46, assuming all other instalments are current. A full October 5 payment would instead leave zero DPD at October 31.

## Answer the manager’s questions • 2½–3 hours

Complete the numbered SQL files and run `python src/analyze.py`. End each file with a result query. Use views for intermediate results. Show counts beside rates.

### Portfolio
1. How much principal was originally lent? Check that joining instalments does not multiply it.
2. What is the annual interest rate weighted by original principal? Divide the sum of principal times rate by total principal.
3. What share of principal belongs to each province?
4. Which employment group has the highest mean original loan amount per loan?

### December risk
5. What fraction of all active loans qualify as 30+ DPD?
6. Compare that rate across score bands below 600, 600–659, 660–719, 720+ and Unknown.
7. Divide each loan’s original principal by annual borrower income. Compare delinquency below 25%, from 25% to below 50%, and at 50% or above. What does this ratio omit for borrowers with multiple loans?
8. Which score band accounts for the most overdue CAD? Include all overdue amounts, even under 30 DPD. Compare with Q6.

### Payment history
9. Which borrowers had at least three consecutive monthly instalments with zero received by each due month’s end on the same loan in 2026? A partial receipt breaks the streak.
10. Calculate month-end 30+ DPD rates for January–December and a trailing mean of three monthly rates beginning in March. Compare Q3 and Q4 average monthly rates in percentage points.
11. Rank the five borrowers with the most overdue CAD per province in December. Combine their loans first, exclude zero balances and break ties by ascending borrower ID.
12. Flag borrowers whose maximum DPD across loans rose by at least 30 days from September to December. How many were current in September?

### Interpretation
13. Can these observations establish that higher interest rates cause missed payments? Identify a confounder.
14. Can original principal and arrears alone establish expected credit loss? Explain what is missing.
15. What additional evidence would you request before changing lending policy?

## Verify and present • 2–2½ hours

- Complete and run `python src/check_spark.py`. Recompute Q5 independently in PySpark. Compare both counts with DuckDB and investigate differences.
- Launch `jupyter lab`. Use review.ipynb for a monthly trend chart and a comparison of score-band rates and overdue dollars. Label units and explain each chart in one sentence.
- Put your recommendation, two supporting figures, one limitation and rerun instructions in README.md. Submit the Git repository with tests, notebook and a one-page executive summary. Prepare a five-minute walkthrough. Explain why the rankings in Q6 and Q8 might differ.
- Check reproducibility from a clean clone. Run all tests and restart the notebook kernel before running all cells.

**Assessment** • Data quality 20% / SQL and financial calculations 35% / PySpark reconciliation 15% / recommendation and charts 20% / reproducibility 10%.

**Optional extension** • For a hypothetical one-year exposure of CAD 1 million, compare expected loss using PD × LGD × EAD under baseline (2%, 35%), moderate (4%, 45%) and severe (8%, 55%) assumptions for default probability and loss given default. Hold exposure at default fixed. Explain why these illustrative scenarios cannot serve as estimates for this portfolio.
