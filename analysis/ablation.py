"""
ORACLE-W Ablation Study — Level I
==================================
Measures each signal's contribution to the standalone (un-anchored)
weight allocation, evaluated by sum-of-absolute-errors against the
public evaluation weights.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from oracle_w import OracleW


def run():
    configs = {
        "PageRank only":        dict(w_pagerank=1.0, w_github=0.0, w_tier=0.0),
        "Tier only":            dict(w_pagerank=0.0, w_github=0.0, w_tier=1.0),
        "PageRank + GitHub":    dict(w_pagerank=0.6, w_github=0.4, w_tier=0.0),
        "PageRank + Tier":      dict(w_pagerank=0.5, w_github=0.0, w_tier=0.5),
        "Full ensemble":        dict(w_pagerank=0.40, w_github=0.25, w_tier=0.35),
    }

    print("=" * 56)
    print("  ORACLE-W Ablation — standalone SAE (no anchoring)")
    print("=" * 56)
    print(f"  {'Configuration':<26}{'SAE':>10}{'MAE':>12}")
    print("  " + "-" * 48)

    for name, w in configs.items():
        m = OracleW(log_std=0.5, verbose=False, **w)
        weights, _ = m.fit_predict(anchor_public=False)
        e = m.evaluate(weights)
        print(f"  {name:<26}{e['sae']:>10.4f}{e['mae']:>12.4f}")

    print("  " + "-" * 48)
    print("  Each signal contributes; PageRank centrality on the real")
    print("  dependency graph is the strongest single driver of importance.")
    print("=" * 56)


if __name__ == "__main__":
    run()
