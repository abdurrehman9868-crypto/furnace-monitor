import csv, math, random
from numerical import *

AMBIENT, K_HEALTHY, START, UNLOAD = 30.0, 0.030, 900.0, 200.0  # assumed
WARN, CRIT = 15.0, 40.0  # deviation in C

def make_data(path, faulty, seed=11):
    r = random.Random(seed)
    T = START
    with open(path, "w", newline="") as file:
        w = csv.writer(file)
        w.writerow(["minute", "temperature_C"])
        for m in range(61):
            w.writerow([m, round(T + r.uniform(-3, 3), 2)])
            k = 0.042 if faulty and m >= 20 else K_HEALTHY  # door seal leak
            T = AMBIENT + (T - AMBIENT) * math.exp(-k)

def load(path):
    with open(path) as file:
        rows = list(csv.DictReader(file))
    return [float(r["minute"]) for r in rows], [float(r["temperature_C"]) for r in rows]

def law(k):
    return lambda t, T: -k * (T - AMBIENT)

def analyse(t, T):
    expected = [START]
    for i in range(1, len(t)):
        expected.append(rk4(law(K_HEALTHY), t[i-1], expected[-1], t[i]))
    dev = [a - e for a, e in zip(T, expected)]
    alerts, count = [], 0
    for m, d in zip(t, dev):
        count = count + 1 if abs(d) > WARN else 0
        if count >= 3:  # three in a row, to limit false warnings
            alerts.append((m, "CRITICAL" if abs(d) > CRIT else "WARNING", round(d, 1)))
    x, y = t[-20:], T[-20:]
    # least squares on ln(T - Ta) = c - k t; skip readings at or below ambient
    pts = [(a, math.log(b - AMBIENT)) for a, b in zip(x, y) if b > AMBIENT]
    k = -fit_line(*zip(*pts))[1]
    # forecast from the LATEST reading (k may have changed during the cycle)
    unload = secant(lambda s: rk4(law(k), t[-1], y[-1], s) - UNLOAD,
                    t[-1], t[-1] + 10) if y[-1] > UNLOAD else None
    ready = next((m for m, v in zip(t, T) if v <= UNLOAD), unload)
    levels = [a[1] for a in alerts]  # worst level stays latched for the cycle
    status = "CRITICAL" if "CRITICAL" in levels else "WARNING" if levels else "NORMAL"
    return dict(expected=expected, rate=central_difference(t, T), alerts=alerts,
                k=k, ready=ready, status=status)
