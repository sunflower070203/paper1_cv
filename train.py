"""训练与验证脚本。用法示例见 README。"""

import argparse
import itertools
import json
import os
import random
import time

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from data import get_loaders
from models import get_backbone


def parse_args():
    p = argparse.ArgumentParser(description="轻量化图像分类训练")
    p.add_argument("--dataset", choices=["cifar10", "neu"], default="cifar10")
    p.add_argument("--data-dir", default="./data")
    p.add_argument("--backbone", choices=["resnet18", "mobilenet_v3_small", "shufflenet_v2_x1_0"], default="resnet18")
    p.add_argument(
        "--attention",
        choices=["none", "se", "cbam", "improved", "dca", "maxonly", "dual_shared", "se_wide"],
        default="none",
    )
    p.add_argument("--img-size", type=int, default=224)
    p.add_argument("--epochs", type=int, default=60)
    p.add_argument("--batch-size", type=int, default=128)
    p.add_argument("--lr", type=float, default=0.05)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--out-dir", default="runs/default")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--train-per-class", type=int, default=None,
                   help="NEU 每类训练样本上限（小样本实验，仅 neu 生效）")
    p.add_argument("--smoke", action="store_true", help="只跑 8 个 batch、1 个 epoch，用于验证链路")
    p.add_argument("--resume", action="store_true", help="从 runs/<out-dir>/last.pt 断点继续训练")
    return p.parse_args()


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def _ckpt_path(out_dir):
    return os.path.join(out_dir, "last.pt")


def _ckpt_config(args):
    return {
        "dataset": args.dataset,
        "backbone": args.backbone,
        "attention": args.attention,
        "img_size": args.img_size,
        "seed": args.seed,
        "train_per_class": args.train_per_class,
    }


def save_checkpoint(path, epoch, model, optimizer, scheduler, best_acc, args):
    torch.save({
        "epoch": epoch,
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "scheduler": scheduler.state_dict(),
        "best_acc": best_acc,
        "config": _ckpt_config(args),
    }, path)


def load_checkpoint(path, model, optimizer, scheduler, args, device):
    ckpt = torch.load(path, map_location=device)
    cfg = _ckpt_config(args)
    for key in cfg:
        if ckpt["config"].get(key) != cfg[key]:
            raise ValueError(
                f"checkpoint 配置不一致: {key}={ckpt['config'].get(key)} vs {cfg[key]}"
            )
    model.load_state_dict(ckpt["model"])
    optimizer.load_state_dict(ckpt["optimizer"])
    scheduler.load_state_dict(ckpt["scheduler"])
    return ckpt["epoch"], ckpt["best_acc"]


def count_params(model):
    return sum(p.numel() for p in model.parameters())


def count_flops(model, img_size, device):
    try:
        from thop import profile

        dummy = torch.zeros(1, 3, img_size, img_size, device=device)
        flops, _ = profile(model, inputs=(dummy,), verbose=False)
        return int(flops)
    except ImportError:
        return None


def train_one_epoch(model, loader, criterion, optimizer, device):
    model.train()
    total, correct, loss_sum = 0, 0, 0.0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        optimizer.zero_grad()
        out = model(x)
        loss = criterion(out, y)
        loss.backward()
        optimizer.step()
        loss_sum += loss.item() * x.size(0)
        total += y.size(0)
        correct += (out.argmax(1) == y).sum().item()
    return loss_sum / total, correct / total


@torch.no_grad()
def evaluate(model, loader, criterion, device):
    model.eval()
    total, correct, loss_sum = 0, 0, 0.0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        out = model(x)
        loss = criterion(out, y)
        loss_sum += loss.item() * x.size(0)
        total += y.size(0)
        correct += (out.argmax(1) == y).sum().item()
    return loss_sum / total, correct / total


def main():
    args = parse_args()
    set_seed(args.seed)
    os.makedirs(args.out_dir, exist_ok=True)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"device: {device} | dataset: {args.dataset} | backbone: {args.backbone} | attention: {args.attention}")

    train_loader, val_loader, num_classes = get_loaders(
        args.dataset, args.data_dir, args.img_size, args.batch_size,
        workers=args.workers, seed=args.seed, train_per_class=args.train_per_class,
    )
    if args.smoke:
        train_loader = itertools.islice(train_loader, 8)

    model = get_backbone(args.backbone, num_classes, args.attention).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.SGD(model.parameters(), lr=args.lr, momentum=0.9, weight_decay=5e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=args.epochs)

    epochs = 1 if args.smoke else args.epochs
    start_epoch, best_acc = 1, 0.0
    if args.resume:
        ckpt_file = _ckpt_path(args.out_dir)
        if not os.path.exists(ckpt_file):
            raise FileNotFoundError(f"--resume 需要 checkpoint: {ckpt_file}")
        last_epoch, best_acc = load_checkpoint(ckpt_file, model, optimizer, scheduler, args, device)
        start_epoch = last_epoch + 1
        print(f"resumed from epoch {last_epoch} (best {best_acc:.4f})")
        if start_epoch > epochs:
            print("checkpoint 已训练到目标 epochs，无需继续")
            return

    for epoch in range(start_epoch, epochs + 1):
        t0 = time.time()
        tr_loss, tr_acc = train_one_epoch(model, train_loader, criterion, optimizer, device)
        va_loss, va_acc = evaluate(model, val_loader, criterion, device)
        scheduler.step()
        if va_acc > best_acc:
            best_acc = va_acc
            torch.save(model.state_dict(), os.path.join(args.out_dir, "best.pt"))
        save_checkpoint(_ckpt_path(args.out_dir), epoch, model, optimizer, scheduler, best_acc, args)
        print(
            f"epoch {epoch}/{epochs} | train acc {tr_acc:.4f} | val acc {va_acc:.4f} "
            f"| best {best_acc:.4f} | {time.time() - t0:.1f}s"
        )

    params = count_params(model)
    flops = count_flops(model, args.img_size, device)
    metrics = {
        "dataset": args.dataset,
        "backbone": args.backbone,
        "attention": args.attention,
        "seed": args.seed,
        "train_per_class": args.train_per_class,
        "best_val_acc": round(float(best_acc), 4),
        "params": params,
        "flops": flops,
    }
    with open(os.path.join(args.out_dir, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
