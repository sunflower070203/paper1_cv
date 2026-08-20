"""模型定义：轻量骨干 + 可插拔注意力模块。"""

import torch
import torch.nn as nn
from torchvision import models


class SEAttn(nn.Module):
    """Squeeze-and-Excitation 通道注意力（baseline 注意力）。"""

    def __init__(self, channels, reduction=16):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.fc = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
            nn.Sigmoid(),
        )

    def forward(self, x):
        b, c, _, _ = x.shape
        w = x.mean(dim=(2, 3))
        w = self.fc(w).view(b, c, 1, 1)
        return x * w


class CBAMAttn(nn.Module):
    """CBAM 简化版：通道注意力（avg+max 共享 MLP）+ 空间注意力。"""

    def __init__(self, channels, reduction=16):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.mlp = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
        )
        self.spatial_conv = nn.Conv2d(2, 1, kernel_size=7, padding=3, bias=False)

    def forward(self, x):
        b, c, _, _ = x.shape
        avg_w = self.mlp(x.mean(dim=(2, 3)))
        max_w = self.mlp(x.amax(dim=(2, 3)))
        channel_w = torch.sigmoid(avg_w + max_w).view(b, c, 1, 1)
        x = x * channel_w

        avg_pool = x.mean(dim=1, keepdim=True)
        max_pool = x.amax(dim=1, keepdim=True)
        spatial_w = torch.sigmoid(self.spatial_conv(torch.cat([avg_pool, max_pool], dim=1)))
        return x * spatial_w


class ImprovedAttn(nn.Module):
    """你的改进模块起点：双池化通道注意力（avg/max 各自过 MLP 再相加）。
    后续把这里替换成你自己的 idea，并保证与 SE/CBAM 公平对比。"""

    def __init__(self, channels, reduction=16):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.fc_avg = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
        )
        self.fc_max = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
        )

    def forward(self, x):
        b, c, _, _ = x.shape
        avg_w = self.fc_avg(x.mean(dim=(2, 3)))
        max_w = self.fc_max(x.amax(dim=(2, 3)))
        w = torch.sigmoid(avg_w + max_w).view(b, c, 1, 1)
        return x * w


class MaxOnlyAttn(nn.Module):
    """Max-pooling-only channel attention（消融：隔离 max 分支本身的作用）。"""

    def __init__(self, channels, reduction=16):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.fc = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
            nn.Sigmoid(),
        )

    def forward(self, x):
        b, c, _, _ = x.shape
        w = self.fc(x.amax(dim=(2, 3))).view(b, c, 1, 1)
        return x * w


class SharedDualAttn(nn.Module):
    """双池化 + 共享 MLP（CBAM 的通道分支，去掉空间注意力）：
    消融——隔离"独立 MLP"与"双池化"哪个贡献了增益。"""

    def __init__(self, channels, reduction=16):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.mlp = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
        )

    def forward(self, x):
        b, c, _, _ = x.shape
        avg_w = self.mlp(x.mean(dim=(2, 3)))
        max_w = self.mlp(x.amax(dim=(2, 3)))
        w = torch.sigmoid(avg_w + max_w).view(b, c, 1, 1)
        return x * w


class SEWideAttn(nn.Module):
    """SE 但 hidden 宽度加倍（reduction=8），参数量匹配 DCA（~87k）：
    消融——隔离"增益是否只是容量效应"。"""

    def __init__(self, channels, reduction=8):
        super().__init__()
        hidden = max(channels // reduction, 8)
        self.fc = nn.Sequential(
            nn.Linear(channels, hidden),
            nn.ReLU(inplace=True),
            nn.Linear(hidden, channels),
            nn.Sigmoid(),
        )

    def forward(self, x):
        b, c, _, _ = x.shape
        w = self.fc(x.mean(dim=(2, 3))).view(b, c, 1, 1)
        return x * w


ATTENTIONS = {
    "se": SEAttn,
    "cbam": CBAMAttn,
    "improved": ImprovedAttn,
    "dca": ImprovedAttn,
    "maxonly": MaxOnlyAttn,
    "dual_shared": SharedDualAttn,
    "se_wide": SEWideAttn,
}


class AttnResNet18(nn.Module):
    """ResNet-18 + 阶段级注意力（插在 layer2/layer3/layer4 输出之后）。"""

    def __init__(self, num_classes, attention="se", reduction=16):
        super().__init__()
        if attention not in ATTENTIONS:
            raise ValueError(f"未知注意力: {attention}，可选 {list(ATTENTIONS)}")
        backbone = models.resnet18(weights=None)
        self.backbone = backbone
        self.attn2 = ATTENTIONS[attention](128, reduction)
        self.attn3 = ATTENTIONS[attention](256, reduction)
        self.attn4 = ATTENTIONS[attention](512, reduction)
        self.backbone.fc = nn.Linear(512, num_classes)

    def forward(self, x):
        x = self.backbone.conv1(x)
        x = self.backbone.bn1(x)
        x = self.backbone.relu(x)
        x = self.backbone.maxpool(x)
        x = self.backbone.layer1(x)
        x = self.backbone.layer2(x)
        x = self.attn2(x)
        x = self.backbone.layer3(x)
        x = self.attn3(x)
        x = self.backbone.layer4(x)
        x = self.attn4(x)
        x = self.backbone.avgpool(x)
        x = torch.flatten(x, 1)
        x = self.backbone.fc(x)
        return x


def get_backbone(name, num_classes, attention="none", reduction=16):
    """按名字构建模型。attention 目前只在 resnet18 上生效。"""
    if name == "resnet18" and attention in ATTENTIONS:
        # se_wide 用 reduction=8 使参数量匹配 DCA（r=16 双 MLP ≈ 87.9k）
        eff_reduction = 8 if attention == "se_wide" else reduction
        return AttnResNet18(num_classes, attention, eff_reduction)
    if attention in ATTENTIONS:
        raise ValueError(f"--attention 目前只在 backbone=resnet18 上生效，当前 backbone={name}")

    if name == "resnet18":
        model = models.resnet18(weights=None)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
        return model
    if name == "mobilenet_v3_small":
        model = models.mobilenet_v3_small(weights=None)
        model.classifier[3] = nn.Linear(model.classifier[3].in_features, num_classes)
        return model
    if name == "shufflenet_v2_x1_0":
        model = models.shufflenet_v2_x1_0(weights=None)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
        return model
    raise ValueError(f"未知骨干: {name}")
