# zaki-zzz

Building **local-first verification tools, resilient transfer protocols, and reproducible ML systems probes** — software where every claim comes with an offline replay receipt.

### Featured Open-Source Projects

| Project | What It Solves | Try Offline / Live |
|---|---|---|
| **[BylineScope](https://github.com/zaki-zzz/BylineScope)** | **Academic paper & bibliography verification workbench** — trace co-first footnotes to PDF/LaTeX lines, search 149,903 ROR institutions offline, recompute table math within rounding bounds, and exchange SHA-256 evidence bundles. | [Portable Releases](https://github.com/zaki-zzz/BylineScope/releases) |
| **[Veritas Context Lab](https://github.com/zaki-zzz/Veritas-Context-Lab)** | **LLM inference non-invariance & long-context lab** — reproducible probes showing how batch partners, cached newline scoring, and chunked prefill flip greedy (`temp=0`) INT8 answers on identical token IDs. | [Interactive Replays](https://zaki-zzz.github.io/Veritas-Context-Lab/results/) |
| **[LanMend](https://github.com/zaki-zzz/LanMend)** | **Resilient LAN file transfer & offline block repair** — merge partial checkpoints across drives when a disk fills up, finish transfers after the sender disconnects, or heal two corrupted copies with a 117-byte patch. | [Browser Rescue Labs](https://zaki-zzz.github.io/LanMend/move/?en) |
| **[RepoMuseum](https://github.com/zaki-zzz/RepoMuseum)** | **3D commit-by-commit GitHub PR replay** — expose mid-PR files hidden by `base..head` diffs and trace vanished paths via violet arcs to byte-identical survivors. | [Live 3D Museum](https://zaki-zzz.github.io/RepoMuseum/?en) |
| **[TableGuard](https://github.com/zaki-zzz/TableGuard)** | Local PDF table review queue with extraction-loss sensitivity checks. | [Overview](https://zaki-zzz.github.io/TableGuard/) |
| **[DemandForecast](https://github.com/zaki-zzz/DemandForecast)** | Leakage-aware time-series demand forecasting under delayed reporting. | [Overview](https://zaki-zzz.github.io/DemandForecast/) |

### Engineering Principles

- **Zero-account & offline-first**: Core tools run locally in a standard browser or with Python's standard library — no cloud lock-in, no hidden telemetry.
- **Byte-level reproducibility**: Checkpoints, parity pages, and audit receipts bind directly to SHA-256 content digests.
- **Strict evidentiary boundaries**: Benchmarks separate controlled synthetic probes from live measurements, and technical checks from formal conclusions.
