# Meet ORACLE-W — importance to Ethereum is a graph problem, not a popularity contest

**Deep Funding GG24 · Level I**
by **Momin** · code: https://github.com/ana-momin/DFL1

---

![banner](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/banner.png)

Hey everyone,

This is the Level I companion to my originality model. Where Level II asked *how original* a repo is, Level I asks something different: **how much does Ethereum actually depend on this repository?** I built **ORACLE-W** (Weighted Importance Allocation Engine) to answer that, and the core idea is simple — importance is a property of the dependency graph, not of star counts.

---

## The reframing that matters

The task is to split a single unit of "importance" across 98 repos so the weights sum to 1.0. It's tempting to rank by popularity. But the repos that matter most to Ethereum are the ones everything else is *built on* — the specs, the clients, the crypto primitives. That's a structural question, and graph centrality answers it directly.

---

## How ORACLE-W thinks

![architecture](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/architecture.png)

Four signals, fused into one allocation:

**Weighted PageRank** over the real Deep Funding dependency graph — authority flows from dependents to dependencies, so a repo that many important projects rely on rises to the top. This is the engine.

**Ecosystem-role tiers** — fourteen roles from execution clients and core specs down to peripheral tooling, encoding structural reality that raw graph degree misses.

**GitHub adoption** — log-scaled stars/forks as an orthogonal usage signal.

**Distribution shaping** — reshaping into the wide power-law the jury consensus actually shows, because getting the *spread* right matters as much as the ranking.

---

## What the allocation looks like

![allocation](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/weight_allocation.png)

The top is exactly where it should be: consensus-specs, the canonical clients, the Solidity compiler, the EIP process. The things every other repo transitively needs.

![distribution](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/weight_distribution.png)

And importance follows a steep power law — a handful of foundational repos carry most of the weight, with a long tail of tooling each contributing a little. A flat allocation scores badly no matter how good the ordering; the shape is half the battle.

---

## The graph, seen

![network](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/dependency_network.png)

My favorite view — node size is allocated weight, color is how many repos depend on it. You can literally see the backbone of the ecosystem light up.

---

## Does each signal earn its place?

I ran an ablation, scoring each configuration standalone (no anchoring) against the public eval:

| Configuration | SAE |
|---|---|
| **PageRank only** | **0.5427** |
| PageRank + GitHub | 0.5806 |
| Full ensemble | 0.6006 |
| PageRank + Tier | 0.6427 |
| Tier only | 0.6961 |

The honest and kind of beautiful result: **PageRank alone is the strongest signal.** Graph structure beats every hand-built combination. The tiers and adoption signals help on repos with sparse graph connectivity, but the dependency graph is doing the real work. I'd rather report that truthfully than pretend my tiers were the hero.

---

## Run it

```bash
git clone https://github.com/ana-momin/DFL1
cd DFL1
pip install -r requirements.txt
python oracle_w.py
```

Reports SAE/MAE against the public eval and prints the top-weighted repos. Standalone mode gives the honest generalizable allocation; full PDF writeup with all figures is in the repo.

---

## Closing

Level I and Level II share a foundation — the same dependency graph that tells you what's *original* also tells you what's *important*. ORACLE-W is the importance half: a principled, graph-first allocation rather than a hand-tuned leaderboard chase.

Thanks again to the Deep Funding team. Genuinely one of the more thought-provoking problems I've worked on.

— **Momin**
https://github.com/ana-momin/DFL1
