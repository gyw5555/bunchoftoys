

import math
import numpy as np
import matplotlib.pyplot as plt

SAFE_ENV = {
    "np": np,
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan,
    "exp": np.exp,
    "log": np.log,
    "log10": np.log10,
    "sqrt": np.sqrt,
    "abs": np.abs,
    "pi": math.pi,
    "e": math.e,
}


def evaluate_function(expr: str, x: np.ndarray) -> np.ndarray:
    expr = expr.replace("^", "**")
    local_env = dict(SAFE_ENV)
    local_env["x"] = x
    y = eval(expr, {"__builtins__": {}}, local_env)
    y = np.asarray(y, dtype=float)
    # Mask discontinuities/asym菜 so Matplotlib doesn't draw vertical jumps
    y[~np.isfinite(y)] = np.nan
    return y


def plot_functions(expressions: list[str], x_min: float = -10, x_max: float = 10, samples: int = 2000):
    x = np.linspace(x_min, x_max, samples)
    fig, ax = plt.subplots(figsize=(8, 5))

    for expr in expressions:
        expr = expr.strip()
        if not expr:
            continue
        y = evaluate_function(expr, x)
        ax.plot(x, y, label=f"y = {expr}", linewidth=2)

    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(0, color="black", linewidth=1)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Python Graphing Calculator")
    ax.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    raw = input("Enter function(s) of x, separated by commas (e.g. sin(x), x**2 - 4): ")
    funcs = raw.split(",")
    plot_functions(funcs)




