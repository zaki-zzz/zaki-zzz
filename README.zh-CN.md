# zaki-zzz

我开发模型评测、论文数据核查和文件恢复工具。[English](https://github.com/zaki-zzz/zaki-zzz/blob/main/README.md)

**选一个例子** · [纸面印着 2025，DOI 链接指向哪里？](https://zaki-zzz.github.io/BylineScope/doi.html#zh/2) · [为什么少了 14 次回退？](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/10037a776eab755865fab6144d64aa846b557c6d/PRIMARY.md) · [坏一个字节需要重传多少？](https://github.com/zaki-zzz/LanMend/blob/c6d40a1f0e2cee4347add53b8537593ef1a3e31f/checks/REPAIR.md)

## 只看总数，会漏掉什么？

**[Veritas](https://github.com/zaki-zzz/Veritas-Context-Lab) · 两个模型的分数都没变，检验结论会变吗？**

[切换到生物学案例](https://zaki-zzz.github.io/Veritas-Context-Lab/threshold.html#zh)。1,000 题中，FP32 仍答对 159 题，INT8 仍答对 134 题。两者共同答对的题目多了一道，单侧精确检验的 p 值从 0.05073 变为 0.04993。[查看逐格变化](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/6ce7019b6679b7a277cdd16e2f19fa6b55dc86b1/PAIRED-THRESHOLD.md#中文)

**[BylineScope](https://github.com/zaki-zzz/BylineScope) · 42.51% 可能对应多少道答对的题？**

假设使用同一批题，每题等权且只计对错，论文的 21 行里有 20 行能找到相容的总数。余下一行的六项合计和汇总值[至少相差 6 题](https://github.com/zaki-zzz/BylineScope/blob/f204a2cb1332bfdc933840f1fd5ec12c662c1fa7/DROP.md#中文)。[试着把汇总值改成模拟值 42.54%](https://zaki-zzz.github.io/BylineScope/drop.html#zh)，看两组范围何时重叠。

**[LanMend](https://github.com/zaki-zzz/LanMend) · 同样坏四页，换个位置要多传多少字节？**

两份副本受损位置互补。对比[连续受损](https://zaki-zzz.github.io/LanMend/release-pages.html#zh/windows/0123/ab)和[交替受损](https://zaki-zzz.github.io/LanMend/release-pages.html#zh/windows/0246/ab)，zsync 以 4 KiB 分块时分别下载 0 和 28,672 字节的文件内容。在 [420 组 Ubuntu 本机回环测试](https://github.com/zaki-zzz/LanMend/blob/d90e4c2f4cd16db295dc81a0c6adb2f546585fd4/checks/RELEASE-PAGES.md#中文)中，LanMend 细粒度模式和 zsync 的 1 KiB 模式均为 0。元数据另计。

[**下载 Three.zip**](https://github.com/zaki-zzz/zaki-zzz/releases/download/replay-1/Three.zip) · [数据与复算方法](https://github.com/zaki-zzz/zaki-zzz/blob/main/REPLAY.md#中文)

用 Python 3.10 以上版本运行 `python -IB Three.zip --zh`，也可以解压后直接打开 `demo/` 内的网页。项目开发与测试使用了 AI 辅助。

### 上游协作

- **PyMuPDF** · 我在 AI 辅助下[提出并验证了负小数支点旋转测试](https://github.com/pymupdf/PyMuPDF/pull/5375#issuecomment-8060948735)。原 PR 作者[确认采纳](https://github.com/pymupdf/PyMuPDF/pull/5375#issuecomment-8157330819)，并在 [c20a7ed](https://github.com/pymupdf/PyMuPDF/commit/c20a7ed8d05f800b24158efb63ce0a30e38451a4) 中加入用例。
- **INSPIRE RefExtract** · 我在 AI 辅助下提交了两项修复提案。[#165](https://github.com/inspirehep/refextract/pull/165) 保留旧式 DOI 的完整后缀。[#166](https://github.com/inspirehep/refextract/pull/166) 让参考文献提取过程保留 PDF 原件。
- **LocalSend** · 我提交了 [PR #3991](https://github.com/localsend/localsend/pull/3991)，提议让浏览器上传的文件保留原始修改时间。

<details>
<summary>更多交互案例与早期实验</summary>

**三项交互实验**

- [Veritas · 第 79 题](https://zaki-zzz.github.io/Veritas-Context-Lab/budget.html#zh/79/qwen/3)　把允许拆开的配对从三对调到四对，哪种排法会让 B 失去领先？
- [BylineScope · 924 组局部排名](https://zaki-zzz.github.io/BylineScope/panels.html#zh)　每个小组都能找到符合条件的改法，为什么整张表仍然无法同时成立？
- [LanMend · 八页恢复](https://zaki-zzz.github.io/LanMend/page-gap.html#zh/single/1/ab)　查看两份副本如何交替补齐缺页，再到搜索边界多加一个字节，看看哪种工具还能找到数据。

<picture>
  <source media="(max-width: 640px)" srcset="compact-zh.svg">
  <img src="cases-zh.svg" alt="Veritas 固定九轮漏检 104 道题。BylineScope 的三行数据两两相容，却无法在指定范围内共用一个总数。LanMend 复用 33,253,132 字节。">
</picture>

### [Veritas](https://github.com/zaki-zzz/Veritas-Context-Lab) · 只换配对，首选会变吗？

[回放第 62 题](https://zaki-zzz.github.io/Veritas-Context-Lab/stability/?lang=zh&item=62)。固定九轮覆盖了全部选项对，B 每轮都领先。第 235 种配对里，C 反超了 B。区别在于哪些选项对同时出现。

在 [1,000 道留出题](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/ec53244b614ad089b85598a4fd1ae2da2bc32587/PRIMARY.md)中，Qwen INT8 有 503 道题能让初始首选落败，固定九轮漏掉其中 104 道。FP32 对照在这批题上没有出现翻转。[算法怎样找到反例](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/ec53244b614ad089b85598a4fd1ae2da2bc32587/MATCHING.md)

[试着拆开一对选项](https://zaki-zzz.github.io/Veritas-Context-Lab/split.html#zh)。在第 416 题的原始记录中，945 种配对和全单条计算都选 J。把示例中的 DE 拆开，D 反超。[重新实测时，全单条的结果也变了](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/8465714cdf1e33adc6c9f735ab7c70de756cdabd/SPLITS.md)。

### [BylineScope](https://github.com/zaki-zzz/BylineScope) · 任意两行都对得上，整张表也一定能对上吗？

[试算三行合成数据](https://github.com/zaki-zzz/BylineScope/blob/238dfcffad707f41ec839b27fc9aa460647248ea/SHARED.md)。把标注实体总数限定在 4,999 到 5,001 之间，任意两行都能共用一个总数，三行一起却无解。继续放宽上限，直到 5,779 才第一次有解。

用同一方法核对 [CoNLL-2003 原文的 34 行结果](https://github.com/zaki-zzz/BylineScope/blob/238dfcffad707f41ec839b27fc9aa460647248ea/COUNTS.md)，每行都与论文列出的总数相容。[下载离线实验包](https://github.com/zaki-zzz/BylineScope/releases/tag/shared-counts-v1)

[试着换 5 句标注](https://zaki-zzz.github.io/BylineScope/#lang=zh&mode=exact&k=5)。在 CoNLL-2002 荷语表中，换 5 句就可能让一对排名反转。同时反转 5 对至少需要换 35 句。[原预测缺失时怎样证明这些边界](https://github.com/zaki-zzz/BylineScope/blob/4502d3495da63a7a4d458395aa291d4b8ba41acc/SENTENCES.md#中文)。

[试用离线排名图](https://github.com/zaki-zzz/BylineScope/releases/tag/rank-changes-v1)。给 12 份公开英文实体识别预测统一改两句标注，[17,205 种假设改法中有 3,388 种会改变排名](https://github.com/zaki-zzz/BylineScope/blob/c6ab7b3370d5ca0a8d06ffa7e7a6ad6c6827f4bc/RANK-CHANGES.md)。其中一种改法会同时反转三对预测结果的排名。

### [LanMend](https://github.com/zaki-zzz/LanMend) · 受损副本能省下多少补传量？

[试着调整补传上限](https://zaki-zzz.github.io/LanMend/move/?zh&case=both)。两个目录里的文件块有重叠，去重后，一个 256 MiB 的文件还需补传 **32 MiB**。

在[另一组恢复试验](https://github.com/zaki-zzz/LanMend/blob/d5e5c703f20e3f39b237d19aaab9ad42d5ea4cad/checks/HANDOFF.md)中，丢失任务数据库后，Windows、Linux 和 macOS 各从同一份受损副本复用了 33,253,132 字节。三端各自使用本机回环。同一输入下，rsync 少传了 282,548 字节的文件内容。

[把两份坏副本拼起来](https://github.com/zaki-zzz/LanMend/blob/eaa19669c796288e4b64eaa814f3523f70e5a033/checks/JOIN.md#中文)。4 MiB 样本上，坏页互补时正文补传量从 16,384 字节降到零，仍需获取清单。Linux 上 zsync 三组都与新版持平。两份副本坏在同四页时，1 KiB 块的 rsync 少传了 75% 的正文。

[如果一份副本多了一段文件头呢？](https://github.com/zaki-zzz/LanMend/blob/c1773f2a0a8168c5ef9a0750ec9716f9589b5cf4/checks/ANCHORS.md#中文) 接收端可以为每份副本单独定位完好块。两份新增文件共做了 48 组 Windows 回环对照。12 组的正文补传量从 16,384 字节降到零，其余 36 组原已为零。[中文图解与离线复算](https://github.com/zaki-zzz/LanMend/releases/tag/anchor-study-1)

**本地复算** · 在任一项目的源码根目录用 Python 3.10 或更高版本运行 `python reproduce.py`，即可核对存档实验。

</details>

### 其他实验

- [RepoMuseum](https://github.com/zaki-zzz/RepoMuseum) · [回放 Requests #6986 的四次提交](https://zaki-zzz.github.io/RepoMuseum/?zh#exhibit=requests-pr-6986)，找出首尾差异中消失的 43 条路径。
- [MtimeScope](https://github.com/zaki-zzz/MtimeScope) · [比对四份样例文件](https://zaki-zzz.github.io/MtimeScope/?zh)的拍摄时间和修改时间。
- [CommitStrata](https://github.com/zaki-zzz/CommitStrata) · [查看 ItsDangerous 的 607 次提交](https://zaki-zzz.github.io/CommitStrata/?zh)，定位反复改写的文件。
- [TableGuard](https://github.com/zaki-zzz/TableGuard) · [27 份文档只能查 7 份，先查哪些？](https://zaki-zzz.github.io/TableGuard/?zh)
- [DemandForecast](https://github.com/zaki-zzz/DemandForecast) · [数据晚到七天，租车量预测会偏多少？](https://zaki-zzz.github.io/DemandForecast/?zh)
