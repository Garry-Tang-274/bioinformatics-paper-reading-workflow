# 合成示例：基因表达分类器
# Synthetic Example: Gene-Expression Classifier

本示例使用虚构数据演示工作流，不对应任何真实患者、论文或实验。

This example uses fictional data to demonstrate the workflow and does not correspond to any real patient, paper, or experiment.

研究问题是：使用一百个基因的表达量能否区分两种合成细胞状态，并在未见批次上保持性能？

The research question is whether expression values from one hundred genes can distinguish two synthetic cell states and retain performance on an unseen batch.

数据包含三个批次，每批次二百个细胞。训练使用前两个批次，测试只使用第三个批次，以避免随机划分掩盖批次依赖。

The data contain three batches with two hundred cells each. The first two batches are used for training and the third batch alone is used for testing so that a random split cannot hide batch dependence.

基线模型是逻辑回归，比较模型是随机森林。主要指标为宏平均 F1，同时报告每类召回率和校准曲线。

The baseline model is logistic regression and the comparison model is a random forest. The primary metric is macro F1, with per-class recall and calibration curves also reported.

如果随机划分得分更高，先核对两种测试集的类别比例、样本难度和重复来源。换了划分，测试对象也可能变了。只留出一个批次，无法据此断定模型利用了批次信息，也无法估计不同新批次间的波动。

If a random split scores higher, check class balance, case difficulty and repeated sample sources in the two test sets. The test population may have changed with the split. A single held-out batch cannot identify batch shortcuts or estimate variation across future batches.

这个例子给出的是设计，没有实测的 F1。拟验证时轮流留出三个批次，两种模型共用划分，预处理和调参都限制在训练数据内，分批列出结果。另见[用 14 条固定预测检查评分单位](scoring-units.md)。

This is a design, with no measured F1. To test it, hold out each batch in turn, use identical splits for both models, fit preprocessing and tune on training data only, and show each held-out score. See also [a separate scoring exercise with 14 fixed predictions](scoring-units.md).
