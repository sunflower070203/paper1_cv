# dca-defect-classification 论文计划书

> 版本：v1.0 ｜ 日期：2026-08-13 ｜ 状态：规划完成，待执行
> 对应技能：academic-paper（plan 模式）、research-paper-writing、academic-pipeline v3.19
> 仓库：https://github.com/sunflower070203/dca-defect-classification（remote 已配置为 origin）

---

## 1. 研究问题与论文论点

**研究问题（一句话）**：在工业缺陷分类的样本稀缺场景下，双池化（avg+max）通道注意力能否比 SE/CBAM 更有效地提升泛化精度，且该优势如何随训练数据量变化？

**论文论点**：在骨干阶段输出后插入双池化通道注意力，在样本稀缺的工业缺陷分类（NEU 每类 20-50 张）下显著优于 SE（N=20 均值 +1.85pp，3 seeds 全胜）且不弱于 CBAM；随训练数据增加优势单调收窄，数据充足时各方法收敛。CIFAR-10 全量作为"数据充足时增益消失"的对照。实验数字见 docs/results.md。

**反方论点与应对（论证压力测试）**：

- "注意力在强 baseline 上收益消失" → 用消融实验 + 多个骨干（ResNet-18 / MobileNetV3-Small / ShuffleNetV2）交叉验证，报告一致性趋势而非单点提升。
- "NEU 太简单，精度已饱和" → 论文叙事从"刷精度"改为"轻量化 + 泛化"，主指标是精度与参数量/FLOPs 的权衡曲线，不是精度绝对值。
- "改进只是工程堆叠" → 方法部分必须给出模块设计动机（为什么双池化：平均池化保留整体响应、最大池化保留显著特征），并用消融证明两个分支各自有贡献。

## 2. 选题依据

- 边缘设备部署需要轻量模型，注意力模块是低成本提点的主流手段，但"阶段级插入"缺少系统性研究。
- 工业缺陷分类（NEU 钢表面缺陷）是公开、小规模、可复现的应用场景，轻量化验证文献相对稀疏。
- 数据集公开、算力要求低（Colab 免费 T4 足够），适合无专业课背景的本科生在 AI 辅助下完成。

## 3. 目标期刊与投稿链

| 次序 | 期刊 | 分区/IF | 费用 | 审稿周期 | 定位 |
|---|---|---|---|---|---|
| 1 | Pattern Recognition Letters | 中科院 3 区，IF≈4 | 0（订阅路线） | 3-4 个月 | 第一投，冲刺 |
| 2 | Neural Processing Letters | 4 区，IF≈2.8 | 0 | 2-4 个月 | 被拒后的 ML 对口转投 |
| 3 | Digital Signal Processing | 3 区，IF≈2.9 | 0 | 3-5 个月 | 若方法叙事偏信号处理 |
| 4 | ETRI Journal | 4 区，IF≈1.6 | 0（免费 OA） | 约 8 周 | 最快闭环兜底 |

**投稿原则**：拒绝不是失败。第一投的成功标准是"完整走完流程 + 拿到高质量审稿意见"，录用是副产品。被拒后按审稿意见修改再转投，一份工作体验 2-3 次完整投稿流程。

## 4. 数据集

### 4.1 CIFAR-10（主实验）

- 来源：torchvision 自动下载（首次运行约 170MB），无需手动准备。
- 规模：10 类，训练 50,000 / 测试 10,000，32×32 彩色。
- 处理：resize 到 224×224（与骨干输入一致），训练用 RandomResizedCrop + 水平翻转。

### 4.2 NEU 钢表面缺陷（泛化实验）

- 来源（任选）：Kaggle 搜索 "NEU surface defect database"；或 GitHub 搜索 "NEU-DET" 镜像仓库。
- 规模：6 类 × 300 张 = 1,800 张，200×200 灰度图，类别均衡。
- 目录组织（代码要求）：

```
data/NEU/crazed/xxx.jpg
data/NEU/inclusion/xxx.jpg
data/NEU/patches/xxx.jpg
data/NEU/pitted_surface/xxx.jpg
data/NEU/rolled_in_scale/xxx.jpg
data/NEU/scratches/xxx.jpg
```

- 划分：代码内 80/20 训练/验证，seed=0 固定，可复现；灰度图在 transform 中统一转 RGB。

### 4.3 数据核查清单

- [ ] NEU 6 个类别文件夹命名与上表完全一致
- [ ] 每类图片数量 = 300，无损坏文件
- [ ] 训练/验证划分在不同 seed 下可复现

## 5. 方法设计

### 5.1 骨干

- `resnet18`：标准基线 + 注意力插入对象（layer2/3/4 之后）
- `mobilenet_v3_small`、`shufflenet_v2_x1_0`：轻量 baseline 对比

### 5.2 注意力模块（论文 novelty 所在）

| 模块 | 说明 | 状态 |
|---|---|---|
| SE | 平均池化 + 单 MLP 通道注意力 | 已实现（baseline） |
| CBAM | 通道（avg+max）+ 空间注意力 | 已实现（baseline） |
| ImprovedAttn | 双池化通道注意力（avg/max 各自过 MLP 再相加） | 已实现为可跑起点，**论文改进在此替换** |

### 5.3 实验矩阵

| 骨干 | 注意力 | CIFAR-10 | NEU |
|---|---|---|---|
| resnet18 | none | 92.48% | 99.44%（饱和） |
| resnet18 | se | 94.84% | 99.44%（饱和） |
| resnet18 | cbam | 94.73% | 99.17%（饱和） |
| resnet18 | improved | 94.55% | 99.44%（饱和） |
| resnet18 | none/se/cbam/improved | — | 小样本 N=20/50/100/229（见 docs/results.md） |
| mobilenet_v3_small | none | 待跑 | 待跑 |
| shufflenet_v2_x1_0 | none | 待跑 | 待跑 |

> 主实验已从"全量刷精度"转向"小样本泛化"：NEU 全量饱和无区分度，小样本曲线显示 improved
> 在样本稀缺时优于 SE/CBAM。完整数字见 docs/results.md。

### 5.4 指标与实验协议

- 指标：top-1 精度、参数量、FLOPs、单张推理延迟（train.py 自动写入 metrics.json）
- 每组 3 个随机种子取均值 ± 标准差
- 必做消融：去掉 ImprovedAttn、替换成 SE/CBAM 各一组
- 所有数字从自己跑的 log 中抄录，代码公开可复现

## 6. 论文章节蓝图（Paper Blueprint）

> 依据 academic-paper plan 模式：每章明确"目的 → 内容 → 读者应带走的认知"。

### 标题候选

- Dual-Pooling Channel Attention for Few-Shot Industrial Surface Defect Classification
- Data Scarcity Reveals Attention: Dual-Pooling Channel Attention for Industrial Defect Classification

### 各章计划

| 章节 | 目的 | 核心内容 | 预期字数 |
|---|---|---|---|
| Abstract | 一句话讲清问题-方法-结果 | 问题 → 双池化注意力 → CIFAR-10/NEU 三个关键数字 → 意义 | 150-250 词 |
| Introduction | 制造紧迫感，亮出 gap 与 3 条贡献 | 边缘部署需求 → 注意力现状 → 阶段级插入未被系统研究 → 贡献列表 | 1 页 |
| Related Work | 三条故事线，导向 gap | 轻量化网络 / 注意力机制 / 工业缺陷分类 | 0.75 页 |
| Method | 让审稿人无法质疑设计动机 | 总体架构图；骨干；注意力模块公式；复杂度分析 | 2 页 |
| Experiments | 用表格说话 | 数据集与实现细节 → 主表 → 消融 → 泛化 → 复杂度 → 可视化 | 2.5 页 |
| Conclusion | 只留一段话 | 结论 + 局限（承认 NEU 简单、只验证了两个数据集） | 0.25 页 |

### 写作质量红线（research-paper-writing）

- 一段只讲一个信息，段首句点明本段作用
- Abstract/Introduction 的每个主要 claim 必须有实验证据对应（claim-evidence map）
- 术语全篇一致，不堆 AI 常用词（delve/crucial/importantly），不用破折号堆砌
- 图表即内容：teaser 图 + pipeline 图 + 最小墨水表格

## 7. 仓库结构与产出物

```
├── PLAN.md            # 本计划书
├── README.md          # 快速开始
├── data.py            # CIFAR-10 / NEU 加载与划分
├── models.py          # 骨干 + 注意力（SE/CBAM/ImprovedAttn）
├── train.py           # 训练/验证/指标统计
├── requirements.txt
├── .gitignore
├── data/              # 数据集（gitignore）
├── runs/              # 实验日志与 metrics.json（gitignore）
├── docs/              # 调研笔记、审稿模拟记录、投稿记录（待建）
├── scripts/           # 数据下载/结果汇总脚本（待建）
├── paper/             # 论文 LaTeX/Markdown 稿件（待建）
└── figures/           # 论文图表代码与输出（待建）
```

## 8. 时间线（2026-09 至 2027-12）

| 时间 | 里程碑 | 对应 pipeline 阶段 |
|---|---|---|
| 2026-09 上 | Colab 环境就绪；CIFAR-10 ResNet-18 baseline 复现（目标 ≥92%） | Stage 1 调研启动 |
| 2026-09 下 | ImprovedAttn 设计并跑通单组实验 | Stage 1 → 2 |
| 2026-10 | NEU 数据就绪；完整实验矩阵（12 组 × 3 seeds）；复杂度表 | Stage 2（写作素材） |
| 2026-11 | 逐节写作（research-paper-writing）；SRTP 立项答辩 | Stage 2 WRITE |
| 2026-12 | 初稿完成 → 模拟审稿 2 轮 → 修改 → 投 PRL | Stage 2.5 → 3 → 4 |
| 2027-01~03 | PRL 审稿期；第二篇选题调研 | 等待 + Stage 1 |
| 2027-04~06 | 大修/录用，或按意见转投 NPL/ETRI；SRTP 中期检查 | Stage 3' / 4' / 4.5 |
| 2027-07~09 | 第一篇录用/见刊；第二篇（新数据集或知识蒸馏扩展）实验启动 | Stage 5 → 新 Pipeline |
| 2027-10~12 | 第二篇投稿；SRTP 结题材料整理 | Stage 6 流程记录 |

## 9. 技能与工具工作流

| 环节 | 触发技能 | 说明 |
|---|---|---|
| 文献调研 | deep-research | 2026-09 启动时跑 lit-review / quick 模式，产出调研笔记到 docs/ |
| 论文写作 | academic-paper（plan → full） | 按第 6 节蓝图逐章写作 |
| 分节打磨 | research-paper-writing | 每节写完立即用段落清晰度检查 |
| 诚信检查 | academic-pipeline Stage 2.5/4.5 | 投稿前与定稿前强制跑（引用/数据 100% 核对） |
| 模拟审稿 | academic-paper-reviewer | 投稿前 full 模式 5 位审稿人；大修后 re-review |
| 修改 | academic-paper（revision） | 按审稿意见逐条回复，不改未要求的内容 |
| 格式化与投稿包 | academic-paper（format-convert + disclosure） | elsarticle 模板、highlights、graphical abstract、AI 使用披露 |
| 代码纪律 | karpathy-guidelines / verification-before-completion | 每个实验数字跑出来才能写进论文 |

## 10. 风险与对策

| 风险 | 对策 |
|---|---|
| 实验跑不完（时间） | 先用 1 个 seed 跑通全矩阵，再补 seed；每个实验设置早停 |
| Colab 免费额度不够 | 小数据集 + 小模型（NEU 仅 1800 张）；Kaggle 30h/周 GPU 备用 |
| PRL 被拒 | 转投链兜底（NPL → ETRI）；审稿意见是核心资产 |
| AI 生成内容被质疑 | 如实披露；每个数字自己复现；答辩/审稿追问能讲清实验细节 |
| 无导师一作可信度 | 公开代码 + 严谨实验协议 + 正式单位署名 |
| GitHub 网络不稳定 | 连接重置时重试；必要时走镜像；本地 git 先保证可回滚 |

## 11. 里程碑检查表

- [ ] CIFAR-10 ResNet-18 baseline ≥ 92%
- [ ] NEU 数据就绪，划分可复现
- [ ] ImprovedAttn 跑通并完成消融（去掉/替换各一组）
- [ ] 完整实验矩阵（6 行 × 2 数据集 × 3 seeds）
- [ ] 初稿完成（PRL 模板 + highlights + graphical abstract）
- [ ] academic-paper-reviewer 模拟审稿 ≥ 2 轮并修改
- [ ] PRL 提交（含 AI 使用披露）
- [ ] 审稿意见处理或转投完成
- [ ] 第一篇录用/见刊
- [ ] 第二篇立项（新数据集或蒸馏扩展）

## 12. 下一步行动

1. GitHub remote 已配置，首次 push 已完成（commit be07fd6）
2. Colab 冒烟测试：`python train.py --dataset cifar10 --backbone resnet18 --attention none --smoke`
3. 下载并组织 NEU 数据集
4. 2026-09 第一周：跑 CIFAR-10 baseline，记录首个数字
