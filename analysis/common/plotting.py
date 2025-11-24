"""
Common plotting utilities to keep figure styling consistent.
"""
from __future__ import annotations

def set_publication_style() -> None:
    import matplotlib.pyplot as plt
    import seaborn as sns

    plt.style.use("seaborn-v0_8-whitegrid")
    sns.set_context("talk")
    sns.set_palette("Set2")
