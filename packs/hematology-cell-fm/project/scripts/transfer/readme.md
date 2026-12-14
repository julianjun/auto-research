# 冻结读出的复核入口

从项目根目录运行。首轮的 [研究报告](../../research/baselines/frozen-transfer/round-one.md)、[离线图表](../../research/baselines/frozen-transfer/report.html)、[配置](../../configs/transfer/frozen.json) 和 [实际依赖版本](../../configs/transfer/environment.json) 都保留在项目中。底图、样本清单及权重不随报告分发。

## 检查当前结果

不执行模型即可核对配置和源头指纹、汇总表、逐类错误转移与链接。深度检查额外读取全部输入和特征文件。

```bash
bash scripts/transfer/run.sh scripts/transfer/verify.py --deep
```

## 运行关系

原始发布在 /public/home/jjhe/dataset。只读审计脚本与原包清单在 scratch/transfer-plan/prep。inventory.py 分别清点 pbc、ku、wbc、cy、mf、att。hash-pairs.cpp 编译为同目录 hash-pairs 供 overlaps.py 调用，verify-pairs.py 和 check-links.py 核查候选，coverage.py 统计各组覆盖。复用已核验的清单，原件校验依据见 [发布记录](../../scratch/transfer-plan/prep/release-audit.md)。

run.sh 调用 DL 环境，优先从 scratch/transfer-plan/lib 加载本轮独立依赖，从发布者本地目录读取 DINOv2 源码和权重。监督 CNN 权重放在 scratch/transfer-plan/weights。模型路径及散列见 prep 下的 vit-sha256.txt 和 cnn-sha256.txt。每次实验通过 rh exp new 登记命令，再由 rh exp run 执行，完成后分别复盘。原始入口与参数可由 rh exp show 加实验编号查看。

| 实验 | run.sh 后的入口 | 依赖和作用 |
|---|---|---|
| EXP-006 | scripts/transfer/prepare.py | 原始图、精确与近重复组、同源划分、原图回贴和真实焦面 |
| EXP-007 | scripts/transfer/encode.py timing | PBC 先测严格加载、输出一致性和预算 |
| EXP-008 | scripts/transfer/encode.py source | PBC 原图、ccrop、区域权重，共五主干 |
| EXP-009 | scripts/transfer/fit.py | 仅在源训练和开发，生成 locked.json |
| EXP-010 与 011 | scripts/transfer/encode.py external 和 scripts/transfer/morphology.py | 锁定后可并行，四来源编码与源端属性分析 |
| EXP-012 | scripts/transfer/predict.py | 先核对锁定文件，再作逐图外测和最近邻索引 |
| EXP-013、016、017 | scripts/transfer/evaluate.py、grouped.py、geometry.py | 分库结果、组内排序、置换与成像切片可并行。014、015 的早期统计留在 run/initial |
| EXP-018、019、020 | scripts/transfer/controls.py、transitions.py、paired.py | 018 依赖 016 的置换参照。020 核对 019 的点估计 |
| EXP-021 | scripts/transfer/cases.py | 依赖 012。私有本地逐图报告，禁止对外转发 |

私有缓存根目录在 scratch/transfer-plan/run，权限为 0700。重跑时使用独立工作副本和新的空缓存目录，避免覆盖原记录。表格只由 scripts/transfer/report.py 从已保存结果重新渲染。分数、区间与转移矩阵的一致性可用 verify.py 复查。初版统计实现保存在本机的 scratch/transfer-plan/run/initial/stats.py。

