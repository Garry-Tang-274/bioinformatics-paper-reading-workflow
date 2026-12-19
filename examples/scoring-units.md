# 一个测试集，两个第一名 / Same predictions, different winners

14 条虚构的二分类预测，来自 4 个组。没有重新训练，也没有换测试集。只改变“平均”这一步，模型 A 就从领先变成落后。

These 14 synthetic binary predictions come from four groups. Keep every prediction and label fixed. Change only the averaging rule, and A goes from first to second.

[逐行预测 / Predictions](predictions.csv) · [计算脚本 / Script](score_units.py) · [已填证据表 / Filled ledger](scoring-evidence.csv)

```sh
python examples/score_units.py
```

在仓库根目录运行，只需 Python 3 标准库。每一格是答对的条数除以该组总条数。

Run at the repository root with Python 3, no packages required. Each cell shows correct predictions over records in that group.

| 组 / Group | A | B |
| --- | ---: | ---: |
| G1 | 7/8 | 4/8 |
| G2 | 1/2 | 1/2 |
| G3 | 1/2 | 1/2 |
| G4 | 0/2 | 2/2 |

**随机抽一行，谁更准？** A 答对 9/14，B 答对 8/14，A 高 **7.143 个百分点**。G1 占 8/14 的权重，A 在这里多答对三条。

**Draw one record uniformly.** A gets 9/14 right and B gets 8/14. A leads by **7.143 percentage points**. G1 carries 8/14 of the weight and accounts for three extra correct answers for A.

**先等概率抽一组，再在组内抽一行呢？** A 的准确率是 (7/8 + 1/2 + 1/2 + 0)/4 = 15/32，B 是 (1/2 + 1/2 + 1/2 + 1)/4 = 5/8。此时 B 高 **15.625 个百分点**。G4 虽然只有两行，却与 G1 同权。

**Draw a group uniformly, then a record within it.** A scores (7/8 + 1/2 + 1/2 + 0)/4 = 15/32 and B scores (1/2 + 1/2 + 1/2 + 1)/4 = 5/8. B leads by **15.625 percentage points**. The two records in G4 now have the same combined weight as all of G1.

## 读论文时要追问什么？ / What to ask of a paper

先问目标是随机一条记录，还是随机一个来源。再分别核对 **划分单位** 和 **评分单位**：即便测试组从未参与训练，逐行计分仍会让大组影响更大。反过来，组间等权也无法消除训练集和测试集共享来源造成的泄漏。

Ask whether the target is a random record or a random source. Check the **split unit** and the **scoring unit** separately. Even on wholly unseen groups, pooled accuracy gives large groups more influence. Equal weighting cannot repair overlap between training and test groups.

例子只有测试预测，没有训练身份，无法核实是否按组留出。四组也不足以据此认定某个模型在新来源上更好。在[证据表](../templates/measurement-evidence.csv)里，把这些未知项留在 `unresolved_item`。

Only test predictions are available here, so training overlap is unknown. Four groups do not establish which model will perform better on new sources. Record those gaps in the [ledger](../templates/measurement-evidence.csv) under `unresolved_item`.
