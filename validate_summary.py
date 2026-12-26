"""Verify the published rounded summaries; not a full historical rerun."""
from decimal import Decimal as D
from pathlib import Path
import csv

assert 4767 + 946 == 5713
assert 8715 + 619 + 41 == 9375
assert 32 + 538 + 49 == 619
assert 547 + 2 == 549
assert 35 + 504 + 8 + 2 == 549
assert 3 + 5 + 2 + 32 + 1 == 43
assert sum([4738, 4626, 4498, 4153, 3603, 2582, 129]) == 24329
for r in csv.DictReader((Path(__file__).parent / "selected-results.csv").open()):
    a,b,p=map(D,(r["units_start"],r["units_end"],r["change_pct"]))
    # Endpoints rounded to nearest .001; printed percentage rounded to .01.
    eps=D(".0005")
    lo=100*((b-eps)/(a+eps)-1)
    hi=100*((b+eps)/(a-eps)-1)
    assert lo-D(".005") <= p <= hi+D(".005"), r
print("7 accounting identities and 8 rounded endpoint checks passed.")
