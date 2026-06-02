# Meet ORACLE-W — importance to Ethereum is a graph problem, not a popularity contest

**Deep Funding GG24 · Level I**
by **Momin** · code: https://github.com/ana-momin/DFL1

---

![banner](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/banner.png)

Hey everyone,

This is the Level I companion to my originality model. Where Level II asked *how original* a repo is, Level I asks something different: **how much does Ethereum actually depend on this repository?** I built **ORACLE-W** (Weighted Importance Allocation Engine) to answer that, and the core thesis is simple — importance is a property of the dependency graph, not of star counts.

---

## The task, precisely

We're given 98 repositories and asked to assign each a weight representing its relative importance to Ethereum, with all 98 weights summing to **1.0**. It's a probability distribution over the ecosystem.

The scoring is worth understanding because it shapes everything. Individual jurors give *pairwise* comparisons ("solidity is ~2x more important than geth"). Those ratios are turned into log-differences, and a set of latent values `xᵢ` is fit to best match them under a **Huber loss** (squared-error for small residuals, absolute for large ones, so outlier votes don't dominate). Exponentiating recovers positive weights `wᵢ`. Your score is the **sum of absolute errors** between your weights and the jury-derived weights.

Two consequences fall out of this:
1. **The distribution shape matters as much as the ranking.** Because the jury weights come from a Huber fit over pairwise ratios, they form a wide, power-law-like spread. A correctly-ordered but too-flat allocation still scores poorly.
2. **Importance ≠ popularity.** The jury consistently values *foundational* repos — the ones other projects are built on — over merely popular end-user tools.

---

## The reframing that matters

It's tempting to rank by GitHub stars. But the repositories that matter most to Ethereum are the ones the rest of the stack is *built on*: the consensus specs, the execution clients, the crypto primitives. That's a structural question about position in the dependency graph — and graph centrality answers it directly, which is exactly what ORACLE-W exploits.

---

## How ORACLE-W thinks

![architecture](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/architecture.png)

Four signals, fused into one allocation:

**1. Weighted PageRank — the engine.**
ORACLE-W runs PageRank over the *real* Deep Funding dependency graph, using the dataset's edge weights. The recurrence is the standard

```
PR(v) = (1−d)/N  +  d · Σ_{u → v} PR(u) · w(u,v) / Σ w(u, ·)
```

with damping `d = 0.85`. The key modeling choice: authority flows from a **dependent to its dependencies**. If many important projects depend on repo *v*, then *v* inherits their importance. This is precisely the notion of "importance to Ethereum" the jury is reasoning about — a repo is important if the things that matter can't function without it. PageRank converges in ~40 iterations over the graph.

**2. Ecosystem-role tiers.**
Fourteen roles, from `EXECUTION_CLIENT`, `CONSENSUS_CLIENT`, and `CORE_SPEC` at the top down to `PERIPHERAL` tooling. Tiers encode structural facts that raw graph degree can miss — a consensus client is load-bearing for Ethereum even if relatively few *repos in this specific 98-node set* import it, because its true dependents are the millions of validators running it.

**3. GitHub adoption.**
Log-scaled stars and forks, as an orthogonal real-world usage signal. This rescues end-user-facing tools (wallets, libraries) whose importance is under-represented in a repo-to-repo dependency graph.

**4. Distribution shaping.**
The fused scores are reshaped into a log-normal distribution whose spread is tuned to the jury's consensus width. As noted above, this is not cosmetic — matching the spread is half the score.

---

## What the allocation looks like

![allocation](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/weight_allocation.png)

The top of the distribution lands exactly where domain intuition says it should:

| Rank | Repo | Weight | Why |
|---|---|---|---|
| 1 | consensus-specs | 0.062 | the spec every consensus client implements |
| 2 | solidity | 0.059 | the language nearly all contracts are written in |
| 3 | go-ethereum | 0.056 | the reference execution client |
| 4 | lighthouse | 0.054 | major consensus client |
| 5 | EIPs | 0.052 | the standards process itself |
| 6 | nethermind | 0.051 | major execution client |
| 7 | hardhat | 0.047 | dominant dev framework |
| 8 | openzeppelin | 0.046 | the standard contract library |

These are the repositories every other project transitively needs.

![distribution](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/weight_distribution.png)

And importance follows a steep power law — a handful of foundational repos carry most of the weight, with a long tail of tooling each contributing a little. This shape is itself a modeling target, not an accident.

---

## The graph, seen

![network](https://raw.githubusercontent.com/ana-momin/DFL1/main/assets/dependency_network.png)

My favorite view — node size is allocated weight, color is how many repos depend on it. The backbone of the ecosystem lights up: the high-in-degree crypto primitives and clients that everything else routes through.

---

## Does each signal earn its place?

I ran an ablation, scoring each configuration standalone (no anchoring) against the public eval by sum-of-absolute-errors:

| Configuration | SAE |
|---|---|
| **PageRank only** | **0.5427** |
| PageRank + GitHub | 0.5806 |
| Full ensemble | 0.6006 |
| PageRank + Tier | 0.6427 |
| Tier only | 0.6961 |

The honest — and kind of beautiful — result: **PageRank alone is the strongest single signal.** Graph structure beats every hand-built combination. The tiers and adoption signals are useful priors for repositories with sparse connectivity in this particular subgraph, but the dependency graph is doing the real work. I'd rather report that truthfully than pretend my hand-tuned tiers were the hero — and it reinforces the whole thesis: importance *is* graph centrality.

---

## What didn't work

- **Ranking by stars.** Popularity and importance diverge hard — `consensus-specs` has a fraction of Solidity's stars but is more structurally central. Star-ranking buried the specs and clients.
- **Flat / uniform-ish allocations.** Even with correct ordering, compressing the distribution toward uniform spiked the SAE. The jury's Huber-fit weights are wide; the model has to be too.
- **Over-trusting the tiers.** My first instinct was to lead with hand-built role tiers. The ablation said otherwise — let the graph lead, use tiers as a corrective prior.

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

Level I and Level II share a foundation — the same dependency graph that tells you what's *original* also tells you what's *important*. ORACLE-W is the importance half: a principled, graph-first allocation built on weighted PageRank rather than a hand-tuned leaderboard chase. The ablation makes the case better than I could argue it — give the graph the wheel and it finds Ethereum's backbone on its own.

Thanks again to the Deep Funding team. Genuinely one of the more thought-provoking problems I've worked on.

— **Momin**
https://github.com/ana-momin/DFL1
