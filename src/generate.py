"""Run from project root. Synthetic teaching data only."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(41)
Path("data").mkdir(exist_ok=True)

def save(name, header, rows):
    with open(f"data/{name}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)

people, loans, payments = [], [], []
for i in range(1, 5001):
    score = round(min(880, max(410, rng.gauss(705, 75))))
    people.append((i, rng.randrange(30, 161)*1000, score if rng.random()>.04 else None,
                   rng.choice(["Employee","Self-employed","Contract"]),
                   rng.choice(["ON","ON","BC","QC","AB","NS"])))
for j in range(1, 8001):
    b = j if j<=5000 else rng.randint(1,5000)
    _, income, score, job, province = people[b-1]
    score = score or 690
    principal = rng.randint(5,50)*1000
    rate = round(.045 + max(0,800-score)*.00035 + rng.random()*.03,4)
    term = rng.choice([36,48,60])
    loans.append((j,b,principal,rate,term,"2025-11-15"))
    r = rate/12
    due = round(principal*r/(1-(1+r)**(-term)))
    risk = .007 + max(0,720-score)*.00028 + .025*principal/income
    missed = False
    for m in range(13):
        day = date(2025,12,15) if not m else date(2026,m,15)
        missed = rng.random() < (.56 if missed else risk*(1.7 if m>=10 else 1))
        paid = rng.choice([0,0,due//2]) if missed else due
        when = day + timedelta(days=rng.choice([0,0,0,3,8,22,42])) if paid else None
        if when and when>date(2026,12,31):
            when, paid = None, 0
        payments.append((len(payments)+1,j,day,when,due,paid))
payments.extend(rng.sample(payments,500))
rng.shuffle(payments)
save("borrowers","borrower_id annual_income credit_score employment_status province", people)
save("loans","loan_id borrower_id loan_amount interest_rate loan_term origination_date", loans)
save("payments","payment_id loan_id due_date payment_date amount_due amount_paid", payments)
