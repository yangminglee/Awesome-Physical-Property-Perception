import numpy as np

rng = np.random.default_rng(0)


def sim(M, D, K, F, g=9.81, T=2.0, dt=1e-4):

    x = v = 0.0
    xs = []
    for t in np.arange(0, T, dt):
        a = (F(t) - M * g - D * v - K * x) / M
        v += a * dt
        x += v * dt
        xs.append(x)
    return np.array(xs)


def prop1():

    F = lambda t: 2 * np.sin(3 * t)
    x1 = sim(1.0, 0.5, 40.0, F)
    x2 = sim(3.0, 1.5, 120.0, lambda t: 3 * F(t))
    print(f"Prop 1  max trajectory difference {np.abs(x1 - x2).max():.1e} m (amplitude {np.ptp(x1):.2f} m)")


def prop2():

    sig, k = 0.02, 300.0
    d = np.linspace(0.001, 0.004, 10)
    ks = [(d @ (k * d + rng.normal(0, sig, d.size))) / (d @ d) for _ in range(20000)]
    print(f"Prop 2  variance Monte Carlo {np.var(ks):.2f}, bound {sig**2 / (d @ d):.2f}")


def prop3():

    c = 1.0
    for D in (1e-3, 4e-3):
        d = np.linspace(0, D, 20001)[1:]
        f = c * d**1.5
        print(f"Prop 3  linear fit to Hertz, depth {D * 1e3:.0f} mm: k̂ = {(f @ d) / (d @ d):.5f}, theory {6 / 7 * c * np.sqrt(D):.5f}")
    R, R0 = 1.44, 1.0
    d = np.linspace(0, 1e-3, 1000)[1:]
    f, phi = 4 / 3 * np.sqrt(R) * d**1.5, 4 / 3 * np.sqrt(R0) * d**1.5
    print(f"Prop 3  radius off by {R / R0 - 1:.0%}: Ê/E = {(f @ phi) / (phi @ phi):.4f}, theory {np.sqrt(R / R0):.4f}")
    k, cd, tau, w = 200.0, 2.0, 0.005, 6.0
    t = np.linspace(0, 10, 200001)
    f = k * 0.01 * np.sin(w * t) + cd * 0.01 * w * np.cos(w * t)
    X = np.c_[0.01 * np.sin(w * (t + tau)), 0.01 * w * np.cos(w * (t + tau))]
    kh, ch = np.linalg.lstsq(X, f, rcond=None)[0]
    print(f"Prop 3  delay {tau * 1e3:.0f} ms: k̂ = {kh:.1f}, ĉ = {ch:.3f}, theory c − kτ = {cd - k * tau:.3f}")


if __name__ == "__main__":
    prop1()
    prop2()
    prop3()
