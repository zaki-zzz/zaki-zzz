# Three experiments in one offline kit

[中文](#中文) · [Download Three.zip](https://github.com/zaki-zzz/zaki-zzz/releases/download/replay-1/Three.zip) · [Pinned inputs](sources.json) · [Attribution](NOTICE.md)

With Python 3.10 or newer, run `python -IB Three.zip` from the download directory. Add `--json` for the full result. You can also extract the file and open the three pages in `demo/` without Python. On Windows, `py -3 -IB Three.zip` selects the installed Python 3 interpreter.

The program verifies five public data files and the three HTML pages against SHA-256 values and recomputes the comparisons locally. It uses no network or installed packages. Each HTML file is the original project demo. Those pages show selected examples. The Python output includes the additional two-sided comparison below.

## Veritas · One question about two tests

[Original study](https://github.com/zaki-zzz/Veritas-Context-Lab/blob/6ce7019b6679b7a277cdd16e2f19fa6b55dc86b1/PAIRED-THRESHOLD.md) · [Recorded counts](data/veritas.json)

Start with the same layout of five pairs of answers for all 1,000 items. In one subject, choose two pairs and reconnect their four labels. Of 264,600 directed changes, 88,200 keep each label in its batch row. Of those, 39,676 also preserve both models' correct totals in all 14 subjects.

At a nominal 5% threshold, **49** of those changes cross the one-sided exact McNemar cutoff and **54** cross the two-sided cutoff. The sets have **zero** changes in common here. Each example below regroups only the 52 biology items. Counts cover all 1,000 items. Indices start at zero.

| Pair layouts | Correct FP32, INT8 | FP32 only, INT8 only | One-sided p | Two-sided p |
| --- | --- | --- | --- | --- |
| 150 → 123 | 159, 134 | (120, 95) → (119, 94) | 0.050726 → 0.049928 | 0.101452 → 0.099856 |
| 284 → 277 | 159, 129 | (125, 95) → (124, 94) | 0.025157 → 0.024633 | 0.050315 → 0.049266 |

Under the conditional null, each disagreement equally favors either model, independently. For discordant counts b and c, use the inclusive upper tail at b out of b+c for FP32's advantage. For the two-sided version double the smaller inclusive tail, capped at one. Compare exact fractions before rounding. [PFI-M](https://www.fragilitymetrics.org/documentation.php) also considers fixed margins using a chi-square threshold. Here we count discrete changes realizable from the recorded pairings. The cases were selected after inspection and reuse the same items. They describe sensitivity to a cutoff. They cannot establish a performance difference.

## BylineScope · Can the task counts add up?

[Original study](https://github.com/zaki-zzz/BylineScope/blob/f204a2cb1332bfdc933840f1fd5ec12c662c1fa7/DROP.md) · [Printed values](data/byline.json) · [Table 2](https://proceedings.iclr.cc/paper_files/paper/2026/file/70de9e3948645a1be2de657f14d85c6d-Paper-Conference.pdf#page=8) · [Table 5](https://proceedings.iclr.cc/paper_files/paper/2026/file/70de9e3948645a1be2de657f14d85c6d-Paper-Conference.pdf#page=17)

Assume the same binary outcomes, equal weight per item and rounding to the printed precision. Enumerate every integer numerator consistent with each task percentage. Compare sums of these counts with counts allowed by the pooled percentage. In the first `transformers` row, six tasks allow **10,754–10,755** successes. A pooled 42.51% of 25,282 allows **10,747–10,748**. Allowing ties at both endpoints leaves the minimum gap at six. The other 20 rows admit a common count. Try **42.54%** as a hypothetical value. Different weights or sample selection would require a new calculation.

## LanMend · Same damage count, different positions

[Original study](https://github.com/zaki-zzz/LanMend/blob/d90e4c2f4cd16db295dc81a0c6adb2f546585fd4/checks/RELEASE-PAGES.md) · [Receipts](data/)

Reconstruct the ranges from intact neighboring blocks in two complementary copies. Check 70 placements × 2 input orders × 3 archive prefixes, each 4 MiB. With 4 KiB blocks, zsync fetched file content in 360 of 420 cases, totaling 3,932,160 bytes. At 1 KiB, zsync matched LanMend fine mode at zero file bytes in all cases. The program lists map and control bytes separately. All three archive types ran on Ubuntu loopback. No device-to-device throughput was measured.

## 中文

下载后用 Python 3.10 或更新版本运行 `python -IB Three.zip --zh`。如需所有数值，改用 `--json`。解压后可以直接双击 `demo/` 里的三个网页。脚本只用本机标准库，先校验 5 个数据文件与 3 个网页的 SHA-256，再做复算。数据涵盖已记录的实验，没有重新运行模型或传输文件。

**Veritas**　只在一科中选两对选项重配。限定每个选项的批次行号不变，且两模型各科得分都不变，剩下 39,676 次有向调整。以 5% 为阈值，单侧精确 McNemar 检验有 49 次跨线，双侧有 54 次，两组没有重合。上表的两行只重配了 52 道生物学题，统计范围都是全部 1,000 题。条件零假设下，分歧独立且两个方向等可能，单侧取偏向 FP32 的含端点尾概率，双侧取较小尾概率的两倍，最大为 1。检验用分数精确比较。示例经过事后筛选，各次调整会重复使用同一道题，仅用于展示判断的敏感性。

**BylineScope**　假设两表使用同一批题，每题等权且只计对错。分别枚举每个任务和总准确率允许的答对题数，再看分项能否相加得到总数。21 行中有 20 行相容。余下一行，6 个任务合计允许 10,754 至 10,755 题，25,282 题的 42.51% 允许 10,747 至 10,748 题。两边都接受舍入边界，最小差距仍有 6 题。42.54% 是模拟输入。若样本或权重不同，需按实际口径重新核算。

**LanMend**　两份副本各有 4 页受损且位置互补。按相邻完好块重建请求范围，对照 70 种位置、两种输入顺序和三种归档文件开头各 4 MiB 的记录。zsync 使用 4 KiB 分块时有 360 组需下载文件内容，共 3,932,160 字节。改用 1 KiB 时与 LanMend 细粒度模式一样，420 组均为零。页表和控制文件单独计数。三种归档都在 Ubuntu 本机回环环境测试。

## Source checkout · 源码复算

```sh
python -IB review.py
python -IB test_review.py
```

A checkout includes the five numerical inputs. To build the kit, save the three original HTML files specified in [sources.json](sources.json) under their listed names in a local `demo/` folder. Run `python -IB bundle.py`. The builder verifies their bytes and does not download files.

仓库含五份数值输入。按来源清单里的文件名将三个原始网页存入 `demo/`，运行 `python -IB bundle.py` 即可在本机生成复算包。
