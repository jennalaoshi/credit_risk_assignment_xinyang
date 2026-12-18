import pandas as pd

borrowers = pd.read_csv("data/borrowers.csv")
loans = pd.read_csv("data/loans.csv")
payments = pd.read_csv("data/payments.csv", parse_dates=["due_date","payment_date"])
# TODO Validate keys, reconcile exceptions and export data/clean_payments.csv.
