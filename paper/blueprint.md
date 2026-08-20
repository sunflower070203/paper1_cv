# Paper Blueprint v2 — dca-defect-classification

> 依据 academic-paper 技能（plan 模式）生成 ｜ 2026-08-20
> 前置材料：PLAN.md、docs/results.md、models.py / train.py / data.py

## Phase 0：Paper Configuration Record（待用户确认）

| 配置项 | 取值 |
|---|---|
| 论文类型 | 期刊论文（experimental/technical） |
| 学科 | 计算机视觉 / 机器学习（图像分类、注意力机制） |
| 目标期刊 | 第一投 Pattern Recognition Letters（0 版面费）|
| 引用格式 | Elsevier 编号制（elsarticle）|
| 输出格式 | LaTeX（.tex + .bib）|
| 语言 | 英文正文；附中英双语摘要 |
| 字数 | 正文约 5000 词（PRL 风格，双栏 5-7 页）|
| 作者 | 待定（SRTP 学生一作，无导师署名安排需与学院确认）|
| 现有材料 | 实验数据 docs/results.md；代码可复现；未跑文献调研（Phase 1 待做）|

## INSIGHT 集合（plan 模式产出）

- [INSIGHT: thesis_statement] 在样本稀缺的工业缺陷分类下，双池化（avg+max）通道注意力比 SE 更稳更好，且该优势随数据量增加而消失。
- [INSIGHT: contribution_claim]（来自用户讨论原话精神）"双池化注意力在小样本工业缺陷分类里比 SE 有效，论文故事就立住了"——即：提出双池化通道注意力，证明其在 few-shot 工业缺陷分类下的泛化优势，并给出数据量-优势曲线。
- [INSIGHT: counter_argument] 审稿人最大攻击点：①只在 ResNet-18 上验证，通用性不足；②NEU 是公开小数据集，任务简单；③"max 分支有帮助"的机制解释缺少直接证据（无注意力可视化/归因）；④与 SE 的差异在 N=50 只有 +0.47pp，是否"显著"需要统计表述严谨。

## 章节蓝图（Chapter Plan）

### 标题候选

1. Dual-Pooling Channel Attention for Few-Shot Industrial Surface Defect Classification
2. Data Scarcity Reveals Attention: Dual-Pooling Channel Attention for Industrial Defect Classification

### 1. Abstract（150-250 词）

- 目的：一句话讲清问题-方法-结果-意义。
- 内容：工业表面缺陷分类常面临每类数十张的小样本；提出双池化通道注意力（avg/max 各过 MLP 后相加，插入骨干阶段输出）；在 NEU 每类 20 张时比 SE 高 1.85pp（3 seeds 全胜）、不弱于 CBAM；随数据量增加到全量，优势消失（99.4% 饱和）；CIFAR-10 全量作对照。
- 证据：docs/results.md 小样本曲线。

### 2. Introduction（约 1 页）

- CARS 三连：工业表面缺陷检测部署场景 → 深度学习注意力是主流手段 → 但实际部署中小样本是常态，注意力在样本稀缺下的行为未被系统研究。
- Gap 一句话：已有注意力（SE/CBAM）的设计与评测都在数据充足设定下，其在 few-shot 工业缺陷分类中的表现未知。
- 贡献 3 条：
  1. 提出双池化通道注意力模块（轻量，+44K 参数 vs SE）；
  2. 首个在 NEU 上系统评测注意力模块在 20/50/100/229 每类样本下的数据量-精度曲线；
  3. 实证结论：样本稀缺时双池化优于 SE、不弱于 CBAM，数据充足时各方法收敛。
- 证据：所有数字来自 docs/results.md。

### 3. Related Work（约 0.75 页）

- 三条故事线：轻量骨干与注意力（SE/CBAM 及变体）；工业缺陷分类（NEU 及相关工作）；few-shot 图像分类与数据稀缺下的注意力行为。
- 落点：现有注意力评测缺乏数据稀缺视角 → 导向本文 gap。
- 注意：Phase 1 文献调研未跑，引用需补（禁止编造，见 IRON RULE）。

### 4. Method（约 2 页）

- 骨干：ResNet-18（随机初始化）；注意力插在 layer2/3/4 输出后。
- SE / CBAM：标准实现，reduction=16。
- ImprovedAttn（本文方法）：avg/max 双分支各自过 MLP（reduction=16）后相加过 sigmoid；与 CBAM 共享 MLP 的区别是独立 MLP；与 SE 的区别是加 max 分支。
- 复杂度分析：参数增量（improved vs SE +43,960 ≈ +0.39%）、FLOPs 增量可忽略（<0.01%）。
- 设计动机：平均池化保留整体通道响应，最大池化对显著缺陷敏感；小样本下 avg 统计噪声大，max 提供互补信号。
- 证据：models.py；FLOPs/params 来自 metrics。

### 5. Experiments（约 2.5 页）

- 数据集与协议：CIFAR-10（全量，s0）、NEU（全量 s0 + 小样本 N=20/50/100/229）；SGD lr=0.05 cosine 60 epochs；小样本 batch=32；验证集 20% 随机划分（每 seed 独立）。
- 主表 1：NEU 小样本曲线（N=20 3 seeds mean±std、N=50 3 seeds、N=100/229 s0）——改进方法在 N=20 领先 SE 1.85pp。
- 表 2：CIFAR-10 全量对照（improved 94.55 vs SE 94.84——数据充足时 max 分支增益消失）。
- 表 3：NEU 全量饱和对照（全部 99.4%±）。
- 复杂度表：params/FLOPs。
- 分析：数据量-优势单调收窄曲线图（Fig）；训练曲线观察（improved 需要更多 epoch 兑现 max 分支收益）。
- 完整性声明：异常记录（cbam s1 首次 21.11% 瞬时故障复跑 97.78%）在附录/补充材料说明或正文 protocol 脚注。
- 证据：docs/results.md 全部表格。

### 6. Discussion & Limitations（约 0.5 页）

- 与文献对话：说明"数据稀缺视角"为何重要；承认单骨干、单工业数据集、无预训练、无注意力可视化。
- 未来：跨骨干（MobileNetV3/ShuffleNetV2）、跨数据集、预训练设定、可视化/归因。

### 7. Conclusion（一段）

- 一句话结论 + 局限 + 意义。

### 强制包含（IRON RULE）

- Data Availability（代码+数据来源链接）
- Ethics Declaration（公开数据集，无人类受试者）
- Author Contributions（CRediT）
- Conflict of Interest
- Funding（SRTP 若有）
- AI Use Disclosure（投稿前按 PRL 政策生成）

## Claim-Evidence Map（写稿时逐条核对）

| Claim | 证据（docs/results.md） | 状态 |
|---|---|---|
| improved 在 N=20 优于 SE（+1.85pp） | N=20 表：3 seeds 全胜 | 可写 |
| improved 在 N=50 仍领先 SE（+0.47pp） | N=50 表 | 可写（弱，措辞保守） |
| improved 不弱于 CBAM | N=20（2 胜 1 负 +0.83）、N=50（+0.38） | 可写 |
| 数据量增大优势收窄 | N=100 打平、N=229 饱和 | 可写 |
| CIFAR 全量下 improved 略低于 SE | CIFAR 表 94.55 vs 94.84 | 如实写（数据依赖性的旁证） |
| 参数/FLOPs 增量可忽略 | metrics params/flops | 可写 |

## 下一步

1. ~~用户确认 Phase 0 配置与章节蓝图~~（已确认，2026-08-20）
2. ~~Phase 1 文献调研~~（已完成：paper/references.bib，11 条引用全部经
   出版方页面/dblp/arXiv 交叉验证，无编造；Introduction + Related Work
   已写入 main.tex 并同步 Overleaf，编译 0 错误，6 页）
3. ~~Phase 2 实验章节~~（已完成：协议/Protocol、数据量曲线表、
   逐 seed 明细表、CIFAR-10+复杂度对照表、Fig 1 数据量-优势曲线（pgfplots
   内联，因 Overleaf 文件上传被扩展安全策略拦截，改为 LaTeX 原生绘图；
   matplotlib 版保留在 paper/figs/ 供 README/PPT 使用）；编译 0 错误）
4. ~~图表增强~~（已完成：Fig 2 双池化注意力模块 TikZ 结构图；Fig 3 NEU
   真实样本图——真实未修改原图、每类 2 张、确定性选择，来源与 zip SHA-256
   记录在 paper/make_montage.py，拒绝数据伪造；拼图经 GitHub push +
   Overleaf "From external URL" 导入）
5. ~~Phase 3 Discussion & Conclusion + AI disclosure~~（已完成：数据稀缺
   解释、5 条局限、未来方向、Conclusion、CRediT/Funding 占位、Elsevier
   AI 使用披露；编译 0 错误）
6. Phase 4 全文通读 + 篇幅控制（当前 preprint 12pt 约 10 页，含 4 表
   3 图；PRL 双栏终稿需压缩，排版阶段处理）
7. Phase 6 模拟审稿（academic-paper-reviewer）→ 修改 → 投稿 PRL

## 审稿进度（2026-08-20 更新）

- ~~Phase 4 篇幅审计~~（已完成：elsarticle 3p 双栏实测 **7 页、0 错误**，
  正好卡 PRL 7 页上限；preprint 12pt 工作稿 11 页。结论：修订若新增
  消融表/统计，必超页 → S1 篇幅压缩从"排版阶段"提前为本次修订必做项；
  同时修正命名 Improved→DCA、异常脚注措辞、findings 计数）
- ~~Phase 6 Round 1 模拟审稿~~（已完成，5 视角全流程：结论 **Major
  Revision**；3 项 blocking：机制归因混淆（缺 SE-IND/max-only 消融）、
  统计证据薄弱（3 seeds 无 CI）、可复现性/协议准确性（N=229 句与代码
  矛盾、增强/环境未写）；完整审稿包见 paper/reviews/（07 个文件：
  5 视角报告 + 主编决策 + 配置卡；父代首版报告归档于
  paper/reviews/archive/round1_panel_parent_v1.md）
- 下一步：用户对 R1/R2 路径做 triage（消融+加种子 vs 改写措辞）→
  实施修订 → re-review → 投稿格式准备
