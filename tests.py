import math
from monitor import *
assert abs(rk4(lambda t, y: -y, 0, 1, 1, 0.1) - math.exp(-1)) < 1e-5
assert central_difference([0,1,2], [0,1,4]) == [2.0]
assert fit_line([0,1,2], [1,3,5]) == (1.0, 2.0)
assert abs(secant(lambda x: x*x-2, 1, 2) - math.sqrt(2)) < 1e-6
h, f = analyse(*load("healthy.csv")), analyse(*load("faulty.csv"))
assert h["status"] == "NORMAL" and not h["alerts"]
assert f["alerts"] and f["alerts"][0][0] >= 20
print("All tests passed")
for n, r in (("healthy", h), ("faulty", f)):
    crit = next((a for a in r["alerts"] if a[1] == "CRITICAL"), None)
    print(n, r["status"], round(r["k"], 4), r["ready"], r["alerts"][:1], crit)

t, T = load("healthy.csv")
early = analyse(t[:41], T[:41])   # forecast case: 200 C not yet reached
exact = math.log(870/170) / K_HEALTHY
print("forecast", early["ready"], "exact", exact)
assert abs(early["ready"] - exact) < 2
