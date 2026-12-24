"""Scores are analyst judgments (0-10) informed by reviews, not lab measurements."""
from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
WEIGHTS = {"camera": 25, "performance": 20, "battery": 15, "ai": 10, "support": 15, "price": 15}

def load(name):
    return pd.read_csv(RAW / f"{name}.csv")

def score(weights=WEIGHTS, price_col="price_current"):
    df = load("scores")
    df["price"] = df[price_col].min() / df[price_col] * 10
    total = sum(weights.values()) or 1
    df["total"] = sum(df[k] * w for k, w in weights.items()) / total * 10
    return df.sort_values("total", ascending=False)

def robustness(price_col="price_current", n=5000):
    """Share of random weightings each phone wins."""
    df = score(price_col=price_col).set_index("phone")[list(WEIGHTS)]
    w = np.random.default_rng(42).dirichlet(np.ones(len(WEIGHTS)), n)
    wins = pd.Series(df.index[(df.values @ w.T).argmax(axis=0)])
    return (wins.value_counts(normalize=True) * 100).reindex(df.index, fill_value=0).round(1)

if __name__ == "__main__":
    for col in ("price_current", "price_launch"):
        print(col, score(price_col=col)[["phone", "total"]].round(1).to_string(index=False), robustness(col).to_string(), sep="\n")
