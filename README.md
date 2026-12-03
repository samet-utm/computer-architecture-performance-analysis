# Computer Architecture Performance Analysis

Academic computer architecture coursework (MECS2313, Universiti Teknologi Malaysia, 2026), curated for a portfolio in December 2026. This project analyzes existing gem5/McPAT simulations and student-run LLBP artifact experiments using ChampSim-format traces. It does not implement a new simulator or branch predictor.

## Part A — Performance and energy analysis

The supplied exports contain 36,000 rows across 12 SPEC CPU2006 integer workloads (3,000 each). The coursework report is titled *Evaluating ILP Design Features with Real Simulation Data*. The ROB analysis uses astar, mcf and hmmer, with 3,000 configurations per workload in the supplied exports. IPC and energy per instruction (EPI) are grouped by ROB size (16, 32, 40, 64, 128); group medians summarize configurations with other varying parameters, not a controlled ROB-only intervention.

- IPC: instructions per cycle.
- EPI: total power (W) × cycles / committed instructions, in nJ/instruction under the 1 GHz assumption in the original analysis notes.

![ROB IPC](figures/rob_ipc.webp)

![ROB EPI](figures/rob_epi.webp)

The recomputed summaries show that IPC gains generally flatten beyond the smaller ROB configurations, while EPI varies by workload. This is descriptive, not a causal estimate of ROB size. The largest median IPC increase is from 16 to 32 ROB entries: 0.024429 (astar), 0.045392 (mcf), and 0.1997665 (hmmer), recomputed from the supplied exports.

### Power-constrained design selection

For astar, the median power budget is 1.0116925 W. Ranking eligible configurations by IPC reproduces the report's top two designs:

| Metric | 002922 | 001550 |
|---|---:|---:|
| IPC | 0.724507 | 0.721999 |
| Power (W) | 0.954695 | 0.928785 |
| Area (mm²) | 24.7455 | 24.8658 |
| EPI (nJ/instruction) | 1.317717 | 1.286407 |

Configuration 002922 maximizes IPC under the budget; 001550 trades approximately 0.35% performance for better energy efficiency. These values were independently checked against the supplied astar CSV. The report also discusses load-queue interactions and Pollack's rule; those additional calculations were not independently recomputed for this portfolio edition.

## Part B — Branch prediction

The LLBP artifact was used to compare tage64kscl, tage512kscl, llbp and llbp-timing on nodeapp-small and a 150 MB whiskey trace excerpt. Main runs used ROI targets of 11 million and 41 million instructions respectively; the warm-up study used 1, 5 and 10 million instructions with a 9 million ROI target. MPKI means mispredictions per thousand instructions.

![Main MPKI](figures/main_mpki.webp)

![Warm-up MPKI](figures/warmup_mpki.webp)

The final coursework report states that tage512kscl reduced MPKI relative to tage64kscl by 26.85% on nodeapp-small and 12.61% on whiskey. The estimated CPI penalty assumes 17 cycles per misprediction, rather than a measured CPI impact. The report also finds that llbp outperformed tage64kscl in MPKI at all three warm-up settings; shifting the warm-up changes the measured instruction window as well as predictor state.

These are archived charts and report findings from the coursework, not newly reproduced simulator results. Original ROI CSVs and logs were not supplied for this portfolio copy, so exact Part B numbers cannot be independently checked here. The command record is reconstructed and should be checked against original shell history.

## Reproducibility

`results/rob_summary.csv` was recomputed from the supplied Part A CSVs using the new portfolio helper `scripts/summarize_rob.py` (Python standard library only). With authorized original CSV exports (`astar.csv`, `mcf.csv`, `hmmer.csv`) in a local directory, run:

```sh
python scripts/summarize_rob.py /path/to/authorized/csvs results/rob_summary.csv
```

`commands.txt` documents the archived extraction and predictor commands; these require the original course inputs, tools and directory layout. This portfolio is not a complete reproduction archive. Raw course data, traces, workbooks, simulator sources and assignment instructions are not redistributed. Parameter ranges and charts are archived outputs.

## Sources and attribution

- Tomusk, *SPEC 2006 Integer Benchmark Suite Simulations*, https://doi.org/10.7488/ds/1584 (CC BY 4.0, per coursework notes). gem5 changeset 9351; McPAT 0.8.
- Schall, *Server Traces for The Last-Level Branch Predictor*, https://doi.org/10.5281/zenodo.13133243 (MIT, per coursework notes).
- LLBP artifact, https://doi.org/10.5281/zenodo.13327112 (CC BY 4.0 archive, per coursework notes); source commit `72f6c48ef4c9b6b3eda6f7041514af466158b4e3`, with `-include cstdint` added for GCC 13.3.0.
- McPAT-Utils, https://github.com/etomzak/McPAT-Utils (GPL-3.0), commit `6a3676508400132a11fbc4aa6fdb7240f860b54e`.

- Xi et al., *Quantifying sources of error in McPAT and potential impacts on architectural studies*, HPCA 2015, https://doi.org/10.1109/HPCA.2015.7056064.

## Scope and academic integrity

This is coursework, not a peer-reviewed publication. The submitted report is not included in this public-portfolio package pending confirmation of course sharing permissions. Part A analyzes published simulation outputs; the student reports running all Part B simulations personally. The report discloses AI assistance for setup, calculations, organization, language editing, formatting and archive preparation. The original report remains unchanged.

Source licenses are recorded from the original reproduction notes. Check university sharing rules and upstream license terms before publishing or redistributing materials. Portfolio documentation and the new analysis helper were prepared with AI assistance. No simulator reruns were performed during portfolio preparation.
