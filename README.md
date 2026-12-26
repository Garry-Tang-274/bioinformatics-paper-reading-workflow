# 生物信息学论文精读与汇报工作流
# Bioinformatics Paper Reading and Presentation Workflow

同一份测试集，按记录算 A 赢，按来源组算 B 赢。读到“性能更好”时，我通常先问：测试时留出了谁，算分时又给了谁更多权重？[用 14 条预测自己算一遍](examples/scoring-units.md)。

On the same test set, A wins by record and B wins by group. When a paper reports a gain, I first ask who was held out and who carried the most weight in the score. [Try it with 14 predictions](examples/scoring-units.md).

做组会时，先选一张支撑主要结论的图，用[证据台账](templates/measurement-evidence.csv)记下比较对象、数据来源和结果，再把作者的解释和自己的推断分开写。

For a journal club, start with one figure behind the central claim. Use the [evidence ledger](templates/measurement-evidence.csv) to record the comparison, data source and result. Keep the authors’ explanation separate from your own inference.

[报告模板](templates/) · [分析提示词](prompts/) · [审计清单](checklists/) · [复现前检查](checklists/reproduction-readiness.md) · [示例](examples/) · [个人主页](https://garry-tang-274.github.io)

[Report templates](templates/) · [Analysis prompts](prompts/) · [Audit checklists](checklists/) · [Reproduction readiness](checklists/reproduction-readiness.md) · [Examples](examples/) · [Portfolio](https://garry-tang-274.github.io)

**如果去掉一个来源，结论还成立吗？** 在仓库根目录运行 `python examples/score_units.py --sensitivity`。脚本每次略去一组，报告剩下的预测中 A 比 B 高或低多少个百分点。

**Would the result survive the loss of one source?** Run `python examples/score_units.py --sensitivity` from the repository root. The script omits one group at a time and reports the difference in accuracy between A and B in percentage points.

## 核心原则
## Core Principles

先解释作者解决的生物学问题，再解释模型；先核对数据来源和划分，再讨论指标；把作者结论、直接证据与自己的推断明确分开。

Explain the biological question before the model; verify data sources and splits before discussing metrics; clearly separate author conclusions, direct evidence, and your own inference.

任何性能数字都应同时记录任务定义、比较基线、测试集组成、统计不确定性、调参预算和潜在泄漏路径。

Every performance number should be recorded together with the task definition, comparison baseline, test-set composition, statistical uncertainty, tuning budget, and potential leakage paths.

## 推荐流程
## Recommended Workflow

### 1. 快速定位
### 1. Orientation

在十五分钟内识别研究问题、主要数据、核心方法、最重要结果和作者声称的贡献。

Within fifteen minutes, identify the research question, main data, core method, most important result, and claimed contribution.

### 2. 建立证据表
### 2. Build an Evidence Table

逐图核对输入、对照、指标、误差线、消融实验和结果适用范围。

Inspect each figure for inputs, controls, metrics, error bars, ablations, and the valid scope of the result.

### 3. 批判性审计
### 3. Critical Audit

重点检查数据泄漏、负样本、批次效应、分布外泛化、统计功效、预训练数据重叠和复现条件。

Audit data leakage, negative sampling, batch effects, out-of-distribution generalization, statistical power, pretraining-data overlap, and reproduction conditions.

### 4. 压缩输出或进入复现
### 4. Compress the Output or Start Reproduction

仅用于汇报时，将信息整理为一页结论摘要、完整精读报告和四至八页组会结构；准备复现时，先冻结论文/代码版本、数据划分、基线、指标、环境和成功标准。

For presentation, compress the analysis into a one-page conclusion summary, a full reading report, and a four-to-eight-slide journal-club structure. Before reproduction, freeze the paper/code version, data split, baselines, metrics, environment, and success criteria.

## 最新方法学补充
## Latest Methodological Additions

[`checklists/claim-and-baseline-audit.md`](checklists/claim-and-baseline-audit.md) 专门核查“提升百分比”“最佳模型”“泛化能力”和“优于基线”等主张。

[`checklists/claim-and-baseline-audit.md`](checklists/claim-and-baseline-audit.md) specifically audits claims about improvement percentages, best models, generalization, and superiority over baselines.

[`checklists/reproduction-readiness.md`](checklists/reproduction-readiness.md) 用于真正开始复现前冻结目标、论文与实现版本、数据划分、基线、指标、环境和成功标准，避免“代码已经跑了但复现对象一直在变”。

[`checklists/reproduction-readiness.md`](checklists/reproduction-readiness.md) freezes the target, paper and implementation versions, data splits, baselines, metrics, environment, and success criteria before reproduction begins, preventing the target from drifting after code is already running.

### 测量与来源核对
### Measurement and Provenance

先使用[测量来源清单](checklists/measurement-provenance.md)核对标签、构建、单位和样本背景，再填写[证据台账](templates/measurement-evidence.csv)。尤其适合数据库记录、实验读数和模型分数混在同一分析中的情况。

Use the [measurement-provenance checklist](checklists/measurement-provenance.md) and [evidence ledger](templates/measurement-evidence.csv) before comparing database labels, experimental readouts and model scores in one analysis.

## 仓库结构
## Repository Structure

```text
bioinformatics-paper-reading-workflow/
├─ prompts/
├─ templates/
├─ checklists/
├─ examples/
├─ CONTRIBUTING.md
└─ README.md
```

`prompts` 保存可复用分析指令，`templates` 保存报告与汇报骨架，`checklists` 保存方法学审计清单，`examples` 保存不依赖论文版权内容的演示。

`prompts` stores reusable analysis instructions, `templates` stores report and presentation skeletons, `checklists` stores methodological audits, and `examples` stores demonstrations that do not depend on copyrighted paper content.

## 使用边界
## Boundaries

本仓库不收录受版权保护的论文全文或高清图表。示例只使用原创概括、合成数据和可公开引用的书目信息。

This repository does not include copyrighted full papers or high-resolution figures. Examples use original summaries, synthetic data, and openly citable bibliographic information only.

工作流不能替代领域专家判断，也不能仅凭摘要评估实验质量。涉及关键图、表格或补充材料时，必须查看原始内容。

The workflow cannot replace domain-expert judgment and cannot evaluate experimental quality from an abstract alone. Key figures, tables, and supplementary materials must be inspected directly.

自动生成的术语解释、数学公式和统计结论必须回到论文、代码或权威资料核验。

Automatically generated terminology explanations, equations, and statistical conclusions must be verified against the paper, code, or authoritative sources.

## 许可
## License

模板与原创文字采用 MIT 许可证。引用具体论文时，请遵守相应出版商、作者和数据提供方的许可条件。

Templates and original text are licensed under the MIT License. When citing specific papers, follow the licensing conditions of the relevant publisher, authors, and data providers.
