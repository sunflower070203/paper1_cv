# DCA-Defect-Classification

[English](README.md) | 简体中文

**DCA（双池化通道注意力）**：面向数据稀缺场景的图像分类注意力模块，在 NEU 表面缺陷数据库上以每类 20–229 张的训练预算评估。

## 特性

- 双池化通道注意力：平均池化与最大池化统计分别经独立 MLP 处理
- 基线（SE、CBAM）与消融变体（`maxonly`、`dual_shared`、`se_wide`）
- 固定种子的小样本协议；每次运行记录精度 / 参数量 / FLOPs
- 可在 CPU 或免费云 GPU（Colab、Kaggle、魔搭）运行

## 依赖

Python 3.8+、PyTorch、torchvision、thop。

```bash
pip install torch torchvision thop
```

## 数据

NEU 表面缺陷数据库（6 类 × 300 张）。图像按如下结构组织：

```
data/NEU/crazing/
data/NEU/inclusion/
data/NEU/patches/
data/NEU/pitted_surface/
data/NEU/rolled-in_scale/
data/NEU/scratches/
```

CIFAR-10 由 torchvision 自动下载。

## 使用

Smoke 测试（约 1 分钟验证链路）：

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 1 --batch-size 32 --out-dir runs/smoke --seed 0 --smoke
```

小样本训练（NEU，每类 N 张）：

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 60 --batch-size 32 --out-dir runs/neu_dca_n20_s0 --seed 0
```

全量训练：

```bash
python train.py --dataset cifar10 --backbone resnet18 --attention dca --epochs 60 --batch-size 128 --out-dir runs/cifar10_dca_s0 --seed 0
```

断点续训：

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 60 --batch-size 32 --out-dir runs/neu_dca_n20_s0 --seed 0 --resume
```

注意力选项：`none`、`se`、`cbam`、`dca`（别名 `improved`）、`maxonly`、`dual_shared`、`se_wide`。

## 结果

NEU 验证集精度（%）：N=20/50 为 3 个种子均值±标准差；N=100/229 为单种子（s0）。

| 注意力 | N=20 | N=50 | N=100 | N=229 |
|---|---|---|---|---|
| none | 88.89±1.83 | 93.80±1.16 | 97.22 | 99.72 |
| SE | 91.48±0.80 | 97.22±1.73 | 98.89 | 99.72 |
| CBAM | 92.50±1.82 | 97.31±0.43 | 99.17 | 99.44 |
| DCA | **93.33±0.97** | **97.69±1.40** | 99.17 | 99.44 |

## 目录结构

```
├── train.py          # 训练与验证
├── data.py           # CIFAR-10 / NEU 数据加载
├── models.py         # 骨干网络 + 注意力模块
├── requirements.txt
├── paper/            # 论文（LaTeX）、图表、消融指南
└── docs/             # 实验记录
```

## 引用

```bibtex
@misc{sun2026dca,
  title  = {Dual-Pooling Channel Attention for Data-Scarce Industrial Surface Defect Classification},
  author = {Sun, Hao},
  year   = {2026},
  note   = {Under review at Pattern Recognition Letters},
  url    = {https://github.com/sunflower070203/dca-defect-classification}
}
```

## 许可证

MIT
