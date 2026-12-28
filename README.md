# zaki-zzz

I build tools for checking files, code and research results locally. Try these three examples with the included data. [简体中文](README.zh-CN.md)

![Three examples. 43 paths missing from a final diff, 32 MiB left to send, and 135 pairings where B loses the lead.](field-notes.svg)

### Start with a question

**[Which files disappeared from the final diff?](https://zaki-zzz.github.io/RepoMuseum/?en#exhibit=requests-pr-6986)**<br>
[RepoMuseum](https://github.com/zaki-zzz/RepoMuseum) replays four commits in Requests #6986. Of 108 paths touched, 43 are absent from the final diff. Follow a violet arc to find the same bytes at another path.

**[Can you finish a 256 MiB transfer with 31 MiB left in your budget?](https://zaki-zzz.github.io/LanMend/move/?en&case=both)**<br>
[LanMend](https://github.com/zaki-zzz/LanMend) finds 224 MiB of reusable blocks across two folders after counting overlaps once. Raise the limit to **32 MiB** to see what changes. The browser demo only calculates sizes.

**[Can a different batch pairing change the answer?](https://zaki-zzz.github.io/Veritas-Context-Lab/stability/?lang=en&item=62)**<br>
[Veritas Context Lab](https://github.com/zaki-zzz/Veritas-Context-Lab) replays Qwen INT8 scores on calibration question 62. B leads in all nine fixed rounds but loses in 135 of the 945 possible pairings for this question. [All experiments](https://zaki-zzz.github.io/Veritas-Context-Lab/results/)

### Inspect files and code

- [MtimeScope](https://github.com/zaki-zzz/MtimeScope) · [Compare four sample files](https://zaki-zzz.github.io/MtimeScope/?en) to spot the gap between a photo’s capture time and its file modification time.
- [CommitStrata](https://github.com/zaki-zzz/CommitStrata) · [Explore 607 ItsDangerous commits](https://zaki-zzz.github.io/CommitStrata/?en) to estimate code age and find files that get rewritten often.
- [BylineScope](https://github.com/zaki-zzz/BylineScope) · [Set up the local evidence map](https://github.com/zaki-zzz/BylineScope/blob/main/README.md) to trace a table discrepancy back to the source row or check an author footnote. [Downloads](https://github.com/zaki-zzz/BylineScope/releases)

### Replay two studies

- [TableGuard](https://github.com/zaki-zzz/TableGuard) · [Which seven of 27 documents would you review?](https://zaki-zzz.github.io/TableGuard/?en) Move the table boundaries and compare how much extraction loss three queues capture.
- [DemandForecast](https://github.com/zaki-zzz/DemandForecast) · [What does a seven-day reporting delay cost?](https://zaki-zzz.github.io/DemandForecast/?en) Compare late forecast inputs with late training labels in a bike rental study.

---

I also proposed preserving original file modification times in web uploads in [LocalSend #3991](https://github.com/localsend/localsend/pull/3991).
