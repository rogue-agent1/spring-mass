#!/usr/bin/env python3
"""Spring-mass-damper system simulator."""
import sys, math

def simulate(m, k, c, x0, v0, dt=0.001, steps=10000):
    x, v = x0, v0; path = [(0, x, v)]
    for i in range(1, steps+1):
        a = (-k*x - c*v) / m
        v += a * dt; x += v * dt
        path.append((i*dt, x, v))
    return path

def natural_freq(k, m): return math.sqrt(k / m)
def damping_ratio(c, k, m): return c / (2 * math.sqrt(k * m))
def damped_freq(wn, zeta): return wn * math.sqrt(1 - zeta**2) if zeta < 1 else 0

def energy(x, v, k, m): return 0.5 * k * x**2 + 0.5 * m * v**2

def main():
    if len(sys.argv) < 2: print("Usage: spring_mass.py <demo|test>"); return
    if sys.argv[1] == "test":
        # Undamped
        path = simulate(1, 100, 0, 1.0, 0, steps=20000)
        assert len(path) == 20001
        E0 = energy(path[0][1], path[0][2], 100, 1)
        Ef = energy(path[-1][1], path[-1][2], 100, 1)
        assert abs(E0 - Ef) / E0 < 0.01
        wn = natural_freq(100, 1); assert abs(wn - 10) < 0.01
        # Overdamped (zeta > 1)
        zeta = damping_ratio(30, 100, 1); assert zeta > 1
        path2 = simulate(1, 100, 30, 1.0, 0, steps=20000)
        assert abs(path2[-1][1]) < 0.01  # settles to 0
        # Underdamped
        zeta2 = damping_ratio(2, 100, 1); assert zeta2 < 1
        wd = damped_freq(10, zeta2); assert wd > 0
        # Critical damping
        c_crit = 2 * math.sqrt(100 * 1)  # = 20
        assert abs(damping_ratio(c_crit, 100, 1) - 1.0) < 0.001
        print("All tests passed!")
    else:
        path = simulate(1, 10, 0.5, 1.0, 0, steps=5000)
        print(f"wn={natural_freq(10,1):.2f}, zeta={damping_ratio(0.5,10,1):.3f}")
        print(f"Final: x={path[-1][1]:.4f}")

if __name__ == "__main__": main()
