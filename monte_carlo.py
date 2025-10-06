
import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple

try:
    import scipy.integrate as spi
    HAS_SCIPY = True
except Exception:
    HAS_SCIPY = False

# Функція та межі інтегрування (можете змінити за потреби)
def f(x: np.ndarray) -> np.ndarray:
    return x**2

a = 0.0
b = 2.0

def monte_carlo_integral(n: int, rng_seed: int = 42) -> Tuple[float, float]:
    """
    Оцінка інтеграла методом Монте-Карло.
    Повертає (estimate, stderr) — значення інтеграла та стандартну помилку оцінки.
    """
    rng = np.random.default_rng(rng_seed)
    xs = rng.uniform(a, b, size=n)
    fx = f(xs)
    mean_fx = fx.mean()
    std_fx = fx.std(ddof=1) if n > 1 else 0.0
    estimate = (b - a) * mean_fx
    stderr = (b - a) * (std_fx / np.sqrt(n)) if n > 1 else 0.0
    return float(estimate), float(stderr)

def exact_integral() -> float:
    # ∫_0^2 x^2 dx = [x^3/3]_0^2 = 8/3
    return 8.0 / 3.0

def scipy_quad_integral():
    if not HAS_SCIPY:
        return None
    val, err = spi.quad(lambda x: x**2, a, b)
    return float(val), float(err)

def make_plot(save_path: str = "integral_plot.png") -> str:
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)
    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, alpha=0.3)
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.axvline(x=a, linestyle='--')
    ax.axvline(x=b, linestyle='--')
    ax.set_title(f'Графік інтегрування f(x)=x^2 від {a} до {b}')
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(save_path, dpi=160)
    plt.close(fig)
    return save_path

if __name__ == "__main__":
    N = 100_000
    est, se = monte_carlo_integral(N)
    exact = exact_integral()
    quad_res = scipy_quad_integral()
    plot_path = make_plot("integral_plot.png")
    print(f"N={N}, MC estimate={est:.6f} ± {se:.6f}")
    print(f"Exact = {exact:.6f}")
    if quad_res:
        print(f"SciPy quad = {quad_res[0]:.6f} (abs_err_est={quad_res[1]:.3e})")
    print(f"Plot saved to: {plot_path}")
