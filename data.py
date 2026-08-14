"""数据加载：CIFAR-10 与 NEU 钢表面缺陷数据集。"""

import os

import torch
from torch.utils.data import DataLoader, Dataset, Subset
from torchvision import datasets, transforms

# 与 torchvision 预训练权重一致的归一化参数（不加载预训练时也统一使用）
MEAN = (0.485, 0.456, 0.406)
STD = (0.229, 0.224, 0.225)


def _train_transform(img_size):
    return transforms.Compose([
        transforms.Lambda(lambda img: img.convert("RGB")),  # NEU 是灰度图，统一转 RGB
        transforms.RandomResizedCrop(img_size, scale=(0.8, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.ToTensor(),
        transforms.Normalize(MEAN, STD),
    ])


def _val_transform(img_size):
    return transforms.Compose([
        transforms.Lambda(lambda img: img.convert("RGB")),
        transforms.Resize(img_size),
        transforms.CenterCrop(img_size),
        transforms.ToTensor(),
        transforms.Normalize(MEAN, STD),
    ])


class _ApplyTransform(Dataset):
    """对已有子集（Subset）在取数时套用指定 transform。"""

    def __init__(self, subset, transform):
        self.subset = subset
        self.transform = transform

    def __len__(self):
        return len(self.subset)

    def __getitem__(self, idx):
        img, label = self.subset[idx]
        return self.transform(img), label


def get_loaders(dataset, data_dir, img_size, batch_size, workers=2, val_split=0.2, seed=0):
    """返回 (train_loader, val_loader, num_classes)。"""
    train_tf = _train_transform(img_size)
    val_tf = _val_transform(img_size)

    if dataset == "cifar10":
        train_ds = datasets.CIFAR10(data_dir, train=True, download=True, transform=train_tf)
        val_ds = datasets.CIFAR10(data_dir, train=False, download=True, transform=val_tf)
        num_classes = 10
    elif dataset == "neu":
        neu_root = os.path.join(data_dir, "NEU")
        if not os.path.isdir(neu_root):
            raise FileNotFoundError(
                f"未找到 {neu_root}，请先按 README 下载并组织 NEU 数据集"
            )
        full_ds = datasets.ImageFolder(neu_root)
        num_classes = len(full_ds.classes)
        n_val = int(len(full_ds) * val_split)
        generator = torch.Generator().manual_seed(seed)
        perm = torch.randperm(len(full_ds), generator=generator).tolist()
        train_idxs = perm[n_val:]
        val_idxs = perm[:n_val]
        train_ds = _ApplyTransform(Subset(full_ds, train_idxs), train_tf)
        val_ds = _ApplyTransform(Subset(full_ds, val_idxs), val_tf)
    else:
        raise ValueError(f"未知数据集: {dataset}")

    train_loader = DataLoader(
        train_ds, batch_size=batch_size, shuffle=True, num_workers=workers
    )
    val_loader = DataLoader(
        val_ds, batch_size=batch_size, shuffle=False, num_workers=workers
    )
    return train_loader, val_loader, num_classes
