import csv
import unittest

class Inputs(unittest.TestCase):
    def test_schedule(self):
        with open("data/payments.csv") as f:
            rows = list(csv.reader(f))[1:]
        self.assertEqual(len(rows),104500)
        self.assertEqual(len(set(map(tuple,rows))),104000)
        self.assertEqual(len({(r[1],r[2]) for r in rows}),104000)
        self.assertEqual({int(r[1]) for r in rows},set(range(1,8001)))
