# DCA-Defect-Classification

[简体中文](README_zh.md) | English

**Dual-Pooling Channel Attention (DCA)** for image classification under data scarcity, evaluated on the NEU surface defect database with per-class training budgets from 20 to 229 images.

## Features

- Dual-pooling channel attention: independent MLPs for average- and max-pooled channel statistics
- Baselines (SE, CBAM) and ablation variants (`maxonly`, `dual_shared`, `se_wide`)
- Few-shot protocol with fixed seeds; accuracy / params / FLOPs logged per run
- Runs on CPU or free cloud GPUs (Colab, Kaggle, ModelScope)

## Requirements

Python 3.8+, PyTorch, torchvision, thop.

```bash
pip install torch torchvision thop
```

## Data

NEU surface defect database (6 classes × 300 images). Organize images as:

```
data/NEU/crazing/
data/NEU/inclusion/
data/NEU/patches/
data/NEU/pitted_surface/
data/NEU/rolled-in_scale/
data/NEU/scratches/
```

CIFAR-10 is downloaded automatically by torchvision.

## Usage

Smoke test (verifies the pipeline in about one minute):

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 1 --batch-size 32 --out-dir runs/smoke --seed 0 --smoke
```

Few-shot training (NEU, per-class budget N):

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 60 --batch-size 32 --out-dir runs/neu_dca_n20_s0 --seed 0
```

Full-data training:

```bash
python train.py --dataset cifar10 --backbone resnet18 --attention dca --epochs 60 --batch-size 128 --out-dir runs/cifar10_dca_s0 --seed 0
```

Resume from checkpoint:

```bash
python train.py --dataset neu --backbone resnet18 --attention dca --train-per-class 20 --epochs 60 --batch-size 32 --out-dir runs/neu_dca_n20_s0 --seed 0 --resume
```

Attention options: `none`, `se`, `cbam`, `dca` (alias `improved`), `maxonly`, `dual_shared`, `se_wide`.

## Results

NEU validation accuracy (%) — mean±std over 3 seeds at N=20/50; single seed (s0) at N=100/229.

| Attention | N=20 | N=50 | N=100 | N=229 |
|---|---|---|---|---|
| none | 88.89±1.83 | 93.80±1.16 | 97.22 | 99.72 |
| SE | 91.48±0.80 | 97.22±1.73 | 98.89 | 99.72 |
| CBAM | 92.50±1.82 | 97.31±0.43 | 99.17 | 99.44 |
| DCA | **93.33±0.97** | **97.69±1.40** | 99.17 | 99.44 |

## Repository Structure

```
├── train.py          # training & validation
├── data.py           # CIFAR-10 / NEU data loaders
├── models.py         # backbones + attention modules
├── requirements.txt
├── paper/            # manuscript (LaTeX), figures, ablation guide
└── docs/             # experimental log
```

## Citation

```bibtex
@misc{sun2026dca,
  title  = {Dual-Pooling Channel Attention for Data-Scarce Industrial Surface Defect Classification},
  author = {Sun, Hao},
  year   = {2026},
  note   = {Under review at Pattern Recognition Letters},
  url    = {https://github.com/sunflower070203/dca-defect-classification}
}
```

## License

MIT
