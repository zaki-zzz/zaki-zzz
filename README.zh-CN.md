# zaki-zzz

我写的工具帮你在本地核查文件、代码和实验结果。下面三个例子都自带数据，打开就能试。 [English](README.md)

![三个样例。首尾差异没显示 43 条路径，跨盘续传还缺 32 MiB，第 62 题中 B 在 945 种配对里有 135 次失去领先。](field-notes.svg)

### 从一个问题开始

**[只看首尾差异，会错过哪些文件？](https://zaki-zzz.github.io/RepoMuseum/?zh#exhibit=requests-pr-6986)**<br>
[RepoMuseum](https://github.com/zaki-zzz/RepoMuseum) 逐次回放 Requests #6986 的四次提交。108 条路径里有 43 条没出现在首尾差异中。沿紫色弧线可以找到内容相同、路径不同的文件。

**[256 MiB 的文件，补传 31 MiB 够吗？](https://zaki-zzz.github.io/LanMend/move/?zh&case=both)**<br>
[LanMend](https://github.com/zaki-zzz/LanMend) 把两个目录里的文件块去重后，能复用 224 MiB。把上限调到 **32 MiB**，观察结果怎么变。网页只试算用量。

**[同一道题，换个配对会改变答案吗？](https://zaki-zzz.github.io/Veritas-Context-Lab/stability/?lang=zh&item=62)**<br>
[Veritas Context Lab](https://github.com/zaki-zzz/Veritas-Context-Lab) 回放 Qwen INT8 校准集第 62 题。B 在固定的九轮里都领先，却在全部 945 种配对中输掉 135 次。这个计数只描述这一题。[全部实验](https://zaki-zzz.github.io/Veritas-Context-Lab/results/)

### 查文件和代码

- [MtimeScope](https://github.com/zaki-zzz/MtimeScope) · [比对四份样例文件](https://zaki-zzz.github.io/MtimeScope/?zh)，找出照片拍摄时间和文件修改时间的差距。
- [CommitStrata](https://github.com/zaki-zzz/CommitStrata) · [查看 ItsDangerous 的 607 次提交](https://zaki-zzz.github.io/CommitStrata/?zh)，估算代码年龄，定位反复改写的文件。
- [BylineScope](https://github.com/zaki-zzz/BylineScope) · [查看本地证据图的使用步骤](https://github.com/zaki-zzz/BylineScope/blob/main/README.zh-CN.md)，从表格差异追溯到原始行，也可以核对署名脚注。[下载](https://github.com/zaki-zzz/BylineScope/releases)

### 复算两项研究

- [TableGuard](https://github.com/zaki-zzz/TableGuard) · [27 份文档只能查 7 份，先查哪些？](https://zaki-zzz.github.io/TableGuard/?zh) 调整表格边界，比较三种选择能覆盖多少抽取损失。
- [DemandForecast](https://github.com/zaki-zzz/DemandForecast) · [数据晚到七天，预测会偏多少？](https://zaki-zzz.github.io/DemandForecast/?zh) 对比预测输入延迟和训练标签延迟对租车量预测的影响。

---

我还给 [LocalSend 提交了一个 PR](https://github.com/localsend/localsend/pull/3991)，让网页上传的文件保留原始修改时间。
