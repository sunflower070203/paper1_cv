# Round-1 修订：消融实验运行说明（Path A）

> 目的：回应模拟审稿 B1（机制归因混淆）——DCA 相对 SE 同时改了"加 max 分支"
> 和"共享 MLP → 独立双 MLP（+43.9k 参数）"，现有实验无法区分"max 池化有用"
> 与"容量变大有用"。补齐三个消融格后，增益归因才能站住。

## 新增变体（已合入 models.py）

| attention 名 | 定义 | 参数（NEU 6 类头） | 隔离什么 |
|---|---|---|---|
| `maxonly` | 只用 max 池化过单个 MLP | 11.22M（=SE） | max 分支本身是否有用 |
| `dual_shared` | avg+max 双池化，共享一个 MLP（CBAM 通道分支，无空间注意力） | 11.22M（=SE） | 双池化 vs 独立 MLP 的贡献 |
| `se_wide` | SE 但 hidden 宽度加倍（reduction=8，代码自动处理） | ~11.27M（≈DCA） | 增益是否只是容量效应 |

对照组已有：`none` / `se` / `cbam` / `improved`（即 DCA）在 N=20/50 × 3 seeds 的数据。

## 运行环境：Kaggle（免费 GPU，周 30h 额度）

### 1. 拉取最新代码

```bash
cd /kaggle/working
git clone https://github.com/sunflower070203/dca-defect-classification.git
cd dca-defect-classification
```

（若目录已存在：`git pull origin main`）

### 2. 准备 NEU 数据（与主实验一致）

在 `data/NEU/<类名>/` 下放 6 类 × 300 张原图，类名：
`crazing` `inclusion` `patches` `pitted_surface` `rolled-in_scale` `scratches`

数据来源与校验见 [make_montage.py](make_montage.py) 头部的 provenance 记录
（GitHub 镜像 SprAJR/NEU-DET，zip SHA-256 `02D5CECC...E91`）。

### 3. 安装依赖

```python
!pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121 -q
```

（Kaggle 默认镜像已带 torch，缺的补装即可；thop 用于 FLOPs：`!pip install thop -q`）

### 4. 跑消融（3 变体 × N∈{20,50} × 3 seeds = 18 次，每次约 2-3 分钟）

```python
import subprocess

variants = ["maxonly", "dual_shared", "se_wide"]
budgets = [20, 50]
seeds = [0, 1, 2]

for v in variants:
    for n in budgets:
        for s in seeds:
            out = f"runs/neu_{v}_n{n}_s{s}"
            cmd = [
                "python", "train.py",
                "--dataset", "neu",
                "--backbone", "resnet18",
                "--attention", v,
                "--train-per-class", str(n),
                "--epochs", "60",
                "--batch-size", "32",
                "--out-dir", out,
                "--seed", str(s),
            ]
            print(">>>", " ".join(cmd))
            subprocess.run(cmd, check=True)
```

### 5. 收集结果

每次运行后 `runs/neu_<v>_n<N>_s<S>/metrics.json` 里是
`best_val_acc` / `params` / `flops`。收集全部 18 个 json：

```python
import json, glob

rows = []
for p in sorted(glob.glob("runs/neu_*_n*_s*/metrics.json")):
    m = json.load(open(p))
    rows.append((m["attention"], m["train_per_class"], m["seed"], m["best_val_acc"], m["params"]))
    print(m["attention"], m["train_per_class"], m["seed"], m["best_val_acc"])
```

把输出贴回对话，我来合并进论文表格并做统计表述。

## 验收标准（跑完自查）

- `maxonly` / `dual_shared` 的 params ≈ 11.22M（=SE）
- `se_wide` 的 params ≈ 11.27M（≈DCA，差 <1k）
- 每类运行 60 epochs、batch 32、验证集 20% 划分（seed 固定）
- 若某次出现训练坍缩（如 val acc 恒为低值），按 round-1 审稿要求：**复跑同 seed 并报告两个值**，不要静默丢弃
