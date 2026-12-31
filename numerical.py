"""Own numerical methods (no NumPy/SciPy)."""
import math

def rk4(f, t0, y0, t1, h=0.5):
    """4th order Runge-Kutta from t0 to t1."""
    n = max(1, math.ceil(abs(t1 - t0) / h))
    h = (t1 - t0) / n
    t, y = t0, y0
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h/2, y + h*k1/2)
        k3 = f(t + h/2, y + h*k2/2)
        k4 = f(t + h, y + h*k3)
        y += h * (k1 + 2*k2 + 2*k3 + k4) / 6
        t += h
    return y

def central_difference(t, y):
    """Cooling rate at interior points."""
    return [(y[i+1] - y[i-1]) / (t[i+1] - t[i-1]) for i in range(1, len(y)-1)]

def fit_line(x, y):
    """Least squares line: returns (intercept, slope)."""
    n, sx, sy = len(x), sum(x), sum(y)
    sxx, sxy = sum(v*v for v in x), sum(a*b for a, b in zip(x, y))
    m = (n*sxy - sx*sy) / (n*sxx - sx*sx)
    return (sy - m*sx) / n, m

def secant(f, x0, x1, tol=1e-6, max_iter=50):
    for _ in range(max_iter):
        f0, f1 = f(x0), f(x1)
        if f1 == f0:
            return None
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if abs(x2 - x1) < tol:
            return x2
        x0, x1 = x1, x2
    return None
