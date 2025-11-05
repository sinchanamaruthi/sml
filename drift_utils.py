import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

def ks_test(base, current, col, alpha=0.05):
    stat, p = stats.ks_2samp(base[col].dropna(), current[col].dropna())
    return {"feature": col, "test": "KS", "p_value": p, "drift": p < alpha}

def chi_square_test(base, current, col, alpha=0.05):
    base_counts = base[col].value_counts().reindex(sorted(set(base[col]) | set(current[col])), fill_value=0)
    curr_counts = current[col].value_counts().reindex(sorted(set(base[col]) | set(current[col])), fill_value=0)
    chi2, p, dof, ex = stats.chi2_contingency(np.vstack([base_counts.values, curr_counts.values]))
    return {"feature": col, "test": "Chi-square", "p_value": p, "drift": p < alpha}

def plot_distribution(base, current, col):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(base[col], bins=20, alpha=0.5, label="Baseline", density=True)
    ax.hist(current[col], bins=20, alpha=0.5, label="Current", density=True)
    ax.set_title(f"Distribution Shift: {col}")
    ax.legend()
    ax.grid(alpha=0.3)
    return fig

def detect_drift(df, time_col, split_date, num_cols, cat_cols, alpha=0.05):
    baseline = df[df[time_col] < split_date]
    current = df[df[time_col] >= split_date]
    results = []

    for col in num_cols:
        results.append(ks_test(baseline, current, col, alpha))
    for col in cat_cols:
        results.append(chi_square_test(baseline, current, col, alpha))

    return pd.DataFrame(results)

