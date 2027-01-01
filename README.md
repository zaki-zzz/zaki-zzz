# zaki-zzz

I build tools for model evaluation, research reporting and file recovery. [简体中文](https://github.com/zaki-zzz/zaki-zzz/blob/main/README.zh-CN.md)

**Try a case** · [The page says 2025. Where does the DOI point?](https://zaki-zzz.github.io/BylineScope/doi.html#en/2) · [Why 14 fewer fallbacks?](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/10037a776eab755865fab6144d64aa846b557c6d/PRIMARY.md) · [Trace the cost of one damaged byte](https://github.com/zaki-zzz/LanMend/blob/c6d40a1f0e2cee4347add53b8537593ef1a3e31f/checks/REPAIR.md)

## What do the totals miss?

**[Veritas](https://github.com/zaki-zzz/Veritas-Context-Lab) · Can the test change if both scores stay fixed?**

[Switch to biology](https://zaki-zzz.github.io/Veritas-Context-Lab/threshold.html#en). FP32 still gets 159 answers right and INT8 gets 134 out of 1,000. One more shared success moves the one-sided exact p-value from 0.05073 to 0.04993. [See how the answers overlap](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/6ce7019b6679b7a277cdd16e2f19fa6b55dc86b1/PAIRED-THRESHOLD.md).

**[BylineScope](https://github.com/zaki-zzz/BylineScope) · How many answers fit 42.51%?**

[Try 42.54%](https://zaki-zzz.github.io/BylineScope/drop.html#en) as a hypothetical edit. With the same equally weighted binary items, 20 of 21 published rows allow a common total. In one row the closest counts are [six answers apart](https://github.com/zaki-zzz/BylineScope/blob/f204a2cb1332bfdc933840f1fd5ec12c662c1fa7/DROP.md).

**[LanMend](https://github.com/zaki-zzz/LanMend) · What does moving four damaged pages cost?**

Compare [adjacent](https://zaki-zzz.github.io/LanMend/release-pages.html#en/windows/0123/ab) and [alternating](https://zaki-zzz.github.io/LanMend/release-pages.html#en/windows/0246/ab) damage. With two complementary copies, zsync at 4 KiB fetched 0 and 28,672 file bytes. LanMend fine mode and zsync at 1 KiB fetched zero in [all 420 Ubuntu loopback cases](https://github.com/zaki-zzz/LanMend/blob/d90e4c2f4cd16db295dc81a0c6adb2f546585fd4/checks/RELEASE-PAGES.md). Metadata costs extra.

[**Download Three.zip**](https://github.com/zaki-zzz/zaki-zzz/releases/download/replay-1/Three.zip) · [Inputs and method](https://github.com/zaki-zzz/zaki-zzz/blob/main/REPLAY.md)

Run `python -IB Three.zip` with Python 3.10+ or unzip it and open any page in `demo/` offline. I use AI assistance for development and testing.

### Upstream work

- **PyMuPDF** · I [suggested and tested](https://github.com/pymupdf/PyMuPDF/pull/5375#issuecomment-8060948735) a rotation around a negative fractional pivot with AI assistance. The PR author [added the regression case](https://github.com/pymupdf/PyMuPDF/pull/5375#issuecomment-8157330819) in [c20a7ed](https://github.com/pymupdf/PyMuPDF/commit/c20a7ed8d05f800b24158efb63ce0a30e38451a4).
- **INSPIRE RefExtract** · I proposed two fixes with AI assistance. [#165](https://github.com/inspirehep/refextract/pull/165) keeps legacy DOI suffixes intact. [#166](https://github.com/inspirehep/refextract/pull/166) extracts references without rewriting the input PDF.
- **LocalSend** · [PR #3991](https://github.com/localsend/localsend/pull/3991) proposes preserving file modification times on browser uploads.

<details>
<summary>Earlier interactive cases</summary>

**Three interactive experiments**

- [Veritas · Question 79](https://zaki-zzz.github.io/Veritas-Context-Lab/budget.html#en/79/qwen/3) · Raise the limit from three split pairs to four. Which schedule costs B the lead?
- [BylineScope · 924 rankings](https://zaki-zzz.github.io/BylineScope/panels.html#en) · Each six-file group can reach its target order. Can one revision satisfy them all?
- [LanMend · Eight pages](https://zaki-zzz.github.io/LanMend/page-gap.html#en/single/1/ab) · Trace each page to its source. Add one byte at the search limit and see which tool still finds the data.

<picture>
  <source media="(max-width: 640px)" srcset="compact.svg">
  <img src="cases.svg" alt="Veritas found 104 reversals missed by nine rounds. BylineScope has three rows that agree in pairs but share no total in the tested range. LanMend reused 33,253,132 bytes.">
</picture>

### [Veritas](https://github.com/zaki-zzz/Veritas-Context-Lab) · Can a different pairing change the winner?

[Replay question 62](https://zaki-zzz.github.io/Veritas-Context-Lab/stability/?lang=en&item=62). B leads in nine rounds that cover every pair. In pairing 235, C wins. The same pairs can appear together in different ways.

On [1,000 held-out questions](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/ec53244b614ad089b85598a4fd1ae2da2bc32587/PRIMARY.md), Qwen INT8's initial choice could lose on 503. Nine rounds missed 104 of those cases. The FP32 control had no reversals on this set. [How the algorithm finds a counterexample](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/ec53244b614ad089b85598a4fd1ae2da2bc32587/MATCHING.md)

[Try a mixed batch](https://zaki-zzz.github.io/Veritas-Context-Lab/split.html#en). In the archived scores for item 416, J wins in all 945 pairings and when every option runs alone. Split just DE in the displayed layout and D wins. [Fresh runs changed the all-single result too](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/8465714cdf1e33adc6c9f735ab7c70de756cdabd/SPLITS.md).

### [BylineScope](https://github.com/zaki-zzz/BylineScope) · Can every pair of rows agree while the table fails?

[Try three synthetic rows](https://github.com/zaki-zzz/BylineScope/blob/238dfcffad707f41ec839b27fc9aa460647248ea/SHARED.md). Each pair of rows can share a gold count between 4,999 and 5,001. No single count works for all three. Expand the range and the first joint solution appears at 5,779.

The same check covers [34 published CoNLL-2003 rows](https://github.com/zaki-zzz/BylineScope/blob/238dfcffad707f41ec839b27fc9aa460647248ea/COUNTS.md). All 34 fit the published counts. [Download the offline experiment](https://github.com/zaki-zzz/BylineScope/releases/tag/shared-counts-v1)

[Change five sentences](https://zaki-zzz.github.io/BylineScope/#lang=en&mode=exact&k=5). On the Dutch CoNLL-2002 table, five sentence-level label changes can reverse one pair. Five simultaneous reversals take at least 35 changed sentences. These are [attainable rankings under fixed, unknown predictions](https://github.com/zaki-zzz/BylineScope/blob/4502d3495da63a7a4d458395aa291d4b8ba41acc/SENTENCES.md).

[Try the offline ranking viewer](https://github.com/zaki-zzz/BylineScope/releases/tag/rank-changes-v1). With 12 published English NER prediction files held fixed, [3,388 of 17,205 two-sentence label revisions](https://github.com/zaki-zzz/BylineScope/blob/c6ab7b3370d5ca0a8d06ffa7e7a6ad6c6827f4bc/RANK-CHANGES.md) change the order. One choice reverses three pairs at once.

### [LanMend](https://github.com/zaki-zzz/LanMend) · What can you recover from damaged copies?

[Set a download limit](https://zaki-zzz.github.io/LanMend/move/?en&case=both). Two folders overlap. Count each block once and a 256 MiB transfer needs **32 MiB** more.

In a [separate recovery test](https://github.com/zaki-zzz/LanMend/blob/d5e5c703f20e3f39b237d19aaab9ad42d5ea4cad/checks/HANDOFF.md), Windows, Linux and macOS each reused 33,253,132 bytes from a damaged copy with no task database. Each transfer used local loopback. On the same input, rsync needed 282,548 fewer literal bytes.

[Combine two damaged copies](https://github.com/zaki-zzz/LanMend/blob/eaa19669c796288e4b64eaa814f3523f70e5a033/checks/JOIN.md#same-input-two-other-tools). On a 4 MiB test file with complementary damage, the receiver cut file payload from 16,384 bytes to zero. It still fetched maps. On Linux, zsync matched all three results. When both copies had the same four bad pages, rsync with 1 KiB blocks sent 75% fewer file bytes.

[What if one copy has an extra header?](https://github.com/zaki-zzz/LanMend/blob/c1773f2a0a8168c5ef9a0750ec9716f9589b5cf4/checks/ANCHORS.md) The receiver now finds a reference in each copy separately. In a Windows loopback test on two additional files, 12 of 48 conditions dropped from 16,384 file bytes to zero. The other 36 already needed zero. [Diagram and offline replay](https://github.com/zaki-zzz/LanMend/releases/tag/anchor-study-1)

**Run any of the three** · From the project's source checkout, run `python reproduce.py` with Python 3.10+ to check the archived comparison.

</details>

### More experiments

- [RepoMuseum](https://github.com/zaki-zzz/RepoMuseum) · [Follow four commits in Requests #6986](https://zaki-zzz.github.io/RepoMuseum/?en#exhibit=requests-pr-6986) to find 43 paths absent from the final diff.
- [MtimeScope](https://github.com/zaki-zzz/MtimeScope) · [Compare capture and modification times](https://zaki-zzz.github.io/MtimeScope/?en) on four sample files.
- [CommitStrata](https://github.com/zaki-zzz/CommitStrata) · [Explore 607 ItsDangerous commits](https://zaki-zzz.github.io/CommitStrata/?en) to find frequently rewritten files.
- [TableGuard](https://github.com/zaki-zzz/TableGuard) · [Choose seven of 27 documents](https://zaki-zzz.github.io/TableGuard/?en) to review for table extraction errors.
- [DemandForecast](https://github.com/zaki-zzz/DemandForecast) · [Measure a seven-day reporting delay](https://zaki-zzz.github.io/DemandForecast/?en) in a bike rental forecast.
