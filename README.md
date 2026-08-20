# 论文一：轻量化图像分类（CIFAR-10 + NEU 钢表面缺陷）

目标：一篇 Pattern Recognition Letters（PRL，3 区，免费投稿/出版）级别的短文。
配方：轻量骨干 + 一个注意力改进 + 双数据集泛化验证。
主实验：CIFAR-10（10 类，5 万张）；泛化实验：NEU 钢表面缺陷（6 类，1800 张）。
成本：0 元。算力：Colab 免费 T4 足够。

**完整研究计划见 [PLAN.md](PLAN.md)**（时间线、仓库结构、数据集、论文蓝图、风险与检查表）。

## 目录结构

```
├── README.md        # 本文件
├── PLAN.md          # 研究计划书
├── requirements.txt
├── data.py          # CIFAR-10 / NEU 数据加载
├── models.py        # 轻量骨干 + 可插拔注意力（SE/CBAM/improved）
└── train.py         # 训练与验证
```

## Colab 快速开始

1. 把 `dca-defect-classification/` 上传到 Colab（或推到 GitHub 后 `git clone`）。
2. 装依赖：

```bash
!pip install torch torchvision numpy thop
```

3. CIFAR-10 baseline（首次运行会自动下载数据集，约 170MB）：

```bash
!python train.py --dataset cifar10 --backbone resnet18 --attention none --epochs 60 --batch-size 128 --out-dir runs/cifar10_resnet18
```

4. 跑通（5 分钟内验证代码链路，1 epoch）：

```bash
!python train.py --dataset cifar10 --backbone resnet18 --attention none --smoke
```

## NEU 数据集准备

NEU 钢表面缺陷数据库（6 类：crazed / inclusion / patches / pitted_surface / rolled_in_scale / scratches）。
下载方式任选：

- Kaggle 搜索 "NEU surface defect database"（推荐，含分类用图像）；
- GitHub 搜索 "NEU-DET" 镜像仓库。

解压后组织成如下结构（每个类一个文件夹，类名与上面 6 个一致）：

```
data/NEU/crazed/xxx.jpg
data/NEU/inclusion/xxx.jpg
data/NEU/patches/xxx.jpg
data/NEU/pitted_surface/xxx.jpg
data/NEU/rolled_in_scale/xxx.jpg
data/NEU/scratches/xxx.jpg
```

代码会自动按 80/20 划分训练/验证（seed=0 固定，可复现）。NEU 只有 1800 张小图，训练很快，建议 epochs 用 30。

```bash
!python train.py --dataset neu --backbone resnet18 --attention none --epochs 30 --img-size 224 --out-dir runs/neu_resnet18
```

## 论文需要的实验矩阵（逐行跑，每组 3 个种子取均值）

| 骨干 | 注意力 | CIFAR-10 | NEU |
|---|---|---|---|
| resnet18 | none（baseline） | ✓ | ✓ |
| resnet18 | se | ✓ | ✓ |
| resnet18 | cbam | ✓ | ✓ |
| resnet18 | improved（你的改进） | ✓ | ✓ |
| mobilenet_v3_small | none | ✓（轻量对比） | ✓ |
| shufflenet_v2_x1_0 | none | ✓（轻量对比） | ✓ |

记录指标：精度、参数量、FLOPs、单张推理耗时（train.py 会把精度/参数量/FLOPs 存到 `runs/<名字>/metrics.json`）。
注意：`--attention` 目前只在 `resnet18` 上生效，其他骨干用于轻量 baseline 对比。

## 断点续训（防 Colab 断连）

每跑完一个 epoch，`runs/<名字>/last.pt` 会自动更新（含模型、优化器、调度器和 best_acc）。断连重连后，加 `--resume` 就能从断点继续，不用从头训：

```bash
!python train.py --dataset cifar10 --backbone resnet18 --attention none --epochs 60 --batch-size 128 --out-dir runs/cifar10_resnet18_none_s0 --seed 0 --resume
```

注意：checkpoint 默认存在 `/content` 里，VM 被回收后同样会丢。要跨会话恢复，把 `--out-dir` 指到 Drive（如 `/content/drive/MyDrive/dca_defect_runs/...`），或每轮训练结束后把 `runs/` 手动拷到 Drive。

## 论文写作检查清单（投 PRL 前逐项核对）

- [ ] baseline 复现精度与公开论文一致（审稿人第一件事就是查这个）
- [ ] 四张对比表：精度 / 参数量 / FLOPs / 推理速度
- [ ] 消融表：去掉改进模块、替换成 SE/CBAM 各一组
- [ ] 3 个随机种子取均值 ± 标准差
- [ ] 代码放 GitHub 公开，README 写明复现命令
- [ ] Overleaf 用 Elsevier elsarticle 模板排版，写 highlights 和 graphical abstract
- [ ] 投稿时按 Elsevier 政策披露 AI 使用情况

## 已知注意点

- NEU 本身很容易饱和（简单网络也能到 98%+），所以它的价值是"泛化验证"，不要在 NEU 上吹精度，把故事放在"轻量化 + 保持精度"和消融上。
- 你的改进模块写在 `models.py` 的 `ImprovedAttn` 里，现在是双池化通道注意力（一个可跑的起点），把它替换成你自己的 idea。
- 无导师一作会被审稿人更严格地看实验真实性：每个数字从自己的 log 里抄，代码公开。
