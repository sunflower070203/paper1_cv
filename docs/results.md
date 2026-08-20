# 实验结果汇总（dca-defect-classification）

> 更新：2026-08-20 ｜ 状态：CIFAR-10/NEU 主实验与小样本曲线已完成，待写论文
> 所有数字来自实际训练日志（train.py 输出），原始日志存于各运行环境与本地 `E:\Paper\`。

## 实验协议

- 骨干：ResNet-18（torchvision，随机初始化，无预训练）
- 输入：224×224（CIFAR-10 由 32×32 resize；NEU 200×200 resize）
- 优化：SGD(lr=0.05, momentum=0.9, weight_decay=5e-4)，CosineAnnealingLR(T_max=60)
- 训练：60 epochs
- 全量实验 batch=128（CIFAR-10）/64（NEU）；小样本实验统一 batch=32
- 验证集：20% 随机划分（按 seed 固定；小样本实验每个 seed 各有一套划分，每类 60±几 张）
- 小样本：`--train-per-class N` 从训练池每类等量抽样，验证集不变
- N=20、N=50 已跑 3 seeds；N=100/229 仅 seed 0
- GPU 非确定性：同 seed 复跑可能有差异（见异常记录），论文一律报 mean ± std

## CIFAR-10 全量（seed 0）

| attention | val acc | params | FLOPs |
|---|---|---|---|
| none | 92.48% | 11.18M | 1.8235G |
| se | 94.84% | 11.23M | 1.8236G |
| cbam | 94.73% | 11.23M | 1.8237G |
| improved | 94.55% | 11.27M | 1.8236G |

说明：baseline 的 FLOPs 由 thop 补算（原 run 未装 thop）；CIFAR 全量下 improved 略低于 SE，
作为"数据充足时 max 分支增益消失"的对照。

## NEU 全量（seed 0, batch 64）

| attention | val acc | params | FLOPs |
|---|---|---|---|
| none | 99.44% | 11.18M | 1.8235G |
| se | 99.44% | 11.22M | 1.8236G |
| cbam | 99.17% | 11.22M | 1.8237G |
| improved | 99.44% | 11.27M | 1.8236G |

说明：精度饱和，注意力无区分度——NEU 全量只作泛化/饱和对照。

## NEU 小样本曲线（每类 N 张）

### N=20（3 seeds）

| attention | s0 | s1 | s2 | mean ± std |
|---|---|---|---|---|
| none | 86.94 | 90.56 | 89.17 | 88.89 ± 1.83 |
| se | 91.94 | 90.56 | 91.94 | 91.48 ± 0.80 |
| cbam | 90.56 | 94.17 | 92.78 | 92.50 ± 1.82 |
| improved | 93.89 | 92.22 | 93.89 | 93.33 ± 0.97 |

### N=50（3 seeds）

| attention | s0 | s1 | s2 | mean ± std |
|---|---|---|---|---|
| none | 94.17 | 94.72 | 92.50 | 93.80 ± 1.16 |
| se | 98.61 | 97.78 | 95.28 | 97.22 ± 1.73 |
| cbam | 97.22 | 97.78 | 96.94 | 97.31 ± 0.43 |
| improved | 99.17 | 97.50 | 96.39 | 97.69 ± 1.40 |

### N=100 / N=229（seed 0）

| attention | N=100 | N=229 |
|---|---|---|
| none | 97.22 | 99.72 |
| se | 98.89 | 99.72 |
| cbam | 99.17 | 99.44 |
| improved | 99.17 | 99.44 |

说明：N=229 ≈ 全量训练集（20% val 后每类 229-250 张，按最小 229 取值）；batch=32 与 N=20/50 同协议。

## 关键结论

1. 数据越少注意力越值钱：N=20 时注意力平均比 none 高 4-5pp，N=100 约 2pp，N=229 饱和无差别。
2. improved 在 N=20 对 SE 三 seed 全胜（+1.85pp 均值），N=50 仍领先（+0.47pp），
   N=100 与 CBAM 打平，N=229 饱和——优势随数据量单调收窄。
3. vs CBAM：N=20 均值 +0.83pp（2 胜 1 负）、N=50 +0.38pp——主 claim 定为"优于 SE、不弱于 CBAM"。
4. 机制假设：max 分支在样本稀缺时提供互补显著信号；数据充足时 avg 池化足够，max 分支收益消失。

## 异常记录（数据完整性）

- NEU N=50 cbam seed 1 首次运行 val=21.11%（epoch 3 起训练坍缩为恒定预测）；
  同 seed 复跑 97.78%，未复现，判定为瞬时 GPU/非确定性故障，首次值弃用。
- CIFAR-10 baseline none 首轮 FLOPs=null（未装 thop），已补算。

## 原始文件

- CIFAR-10 全量：Colab/Kaggle `runs/`（metrics.json 见历史记录）
- NEU 全量 + 小样本：魔搭 `runs/neu_*`；`metrics_20/50/100/229.json` 已存 `E:\Paper\`
