"""Finite-archive comparison; times in millions of revolutions."""
from fractions import Fraction as F
from pathlib import Path
from statistics import mean
from itertools import combinations
import csv

CAP = 20
WITNESS = {0: (5, 10, 12, 15, 17), 1: (5, 7, 10, 15)}

def load():
    lines = Path(__file__).with_name('MCCOOL82.DAT').read_text().splitlines()
    rows = [[min(F(v), CAP) for v in s.split()] for s in lines if not s.startswith('#')]
    return list(zip(*rows))

def observe(groups, arm, t):
    return F(sum(x > t for x in groups[arm]), len(groups[arm]))

def lower(reports):
    # Right rectangles for A, left rectangles for B. Monotonicity
    # propagates lower bounds backwards and upper bounds forwards.
    a = sum(max([F(0)] + [v for (g,t),v in reports.items() if g == 0 and t >= j])
            for j in range(1,CAP+1))
    b = sum(min([F(1)] + [v for (g,t),v in reports.items() if g == 1 and t <= j])
            for j in range(CAP))
    return a-b

def certificate(groups):
    return {(a,t):observe(groups,a,t) for a, times in WITNESS.items() for t in times}

def chronological(groups):
    reports = {}
    for t in range(1,CAP):
        for a in (0,1):
            reports[a,t] = observe(groups,a,t)
            bound = lower(reports)
            yield len(reports), bound
            if bound > 1:
                return

if __name__ == '__main__':
    data = load()
    with open('comparisons.csv','w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['A','B','exact_gap','chronological_reports','lower_bound','certified'])
        for b,a in combinations(range(5),2):
            groups = data[a],data[b]
            n,lb = list(chronological(groups))[-1]
            writer.writerow([a+1,b+1,float(mean(groups[0])-mean(groups[1])),n,float(lb),lb>1])
    pair = data[4], data[3]
    n,lb = list(chronological(pair))[-1]
    w = certificate(pair)
    print('Capped means:', *map(float,map(mean,pair)))
    print('Witness:',len(w),float(lower(w)))
    print('Chronological:',n,float(lb))
    print('Report reduction: {:.1%}'.format(1-len(w)/n))
