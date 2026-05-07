<p align="center">
  <a href="#简体中文">简体中文</a> &nbsp;|&nbsp;
  <a href="#繁體中文">繁體中文</a> &nbsp;|&nbsp;
  <a href="#english">English</a>
</p>

---

<h1 align="center">FinCalc</h1>

<p align="center">
  <strong>Lightweight Financial Calculator Toolbox CLI</strong><br/>
  轻量级金融计算器命令行工具箱
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-v1.0.0-blue" alt="version"/>
  <img src="https://img.shields.io/badge/python-3.8+-green" alt="python"/>
  <img src="https://img.shields.io/badge/license-MIT-orange" alt="license"/>
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="zero dependencies"/>
</p>

---

## 简体中文

### 项目介绍

FinCalc 是一款**轻量级金融计算器命令行工具箱**，专为量化分析师、个人投资者和金融从业者打造。只需一行命令，即可完成 DCF 估值、复利计算、投资组合分析、贷款规划、税收优化等常见金融计算任务。

**为什么选择 FinCalc？**

- **零依赖**：纯 Python 实现，无需安装任何第三方库，`pip install` 即用
- **开箱即用**：交互式向导模式 + 命令行参数直传，两种方式任你选
- **专业输出**：彩色终端输出 + 表格化展示，数据一目了然
- **数据友好**：支持 CSV 数据导入，轻松对接你的投资数据
- **跨平台**：Windows / macOS / Linux 全平台兼容

---

### 核心特性

| 特性 | 说明 |
|------|------|
| **DCF 估值模型** | 自由现金流折现估值、WACC 加权平均资本成本计算、敏感性分析矩阵 |
| **复利计算器** | 单利 / 复利计算、定期定额投资回报模拟 |
| **投资组合分析** | 收益率、波动率、夏普比率、最大回撤、VaR、相关性矩阵 |
| **贷款计算器** | 等额本息 / 等额本金双模式、年度还款明细表 |
| **税收计算器** | 资本利得税计算、持有期优化对比建议 |
| **WACC 计算** | 加权平均资本成本独立计算模块 |

---

### 快速开始

**安装**

```bash
pip install fincalc
```

**验证安装**

```bash
fincalc --version
```

**交互式向导**

```bash
fincalc
```

运行后会进入交互式向导模式，按照提示选择功能模块并输入参数即可。

---

### 详细使用指南

#### 1. DCF 估值模型

DCF（Discounted Cash Flow，自由现金流折现）模型是估值领域最经典的方法之一。FinCalc 提供了完整的 DCF 计算能力，包括基础估值和敏感性分析。

**命令格式**

```bash
fincalc dcf --cash-flows <现金流列表> --discount-rate <折现率> [--terminal-growth <终值增长率>] [--sensitivity]
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--cash-flows` | 各期自由现金流，逗号分隔 | `100,120,140,160,180` |
| `--discount-rate` | 折现率（百分比） | `10` |
| `--terminal-growth` | 终值永续增长率（可选） | `2` |
| `--sensitivity` | 启用敏感性分析矩阵（可选标志） | — |

**示例：基础 DCF 估值**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10
```

**示例：含敏感性分析的 DCF 估值**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10 --sensitivity
```

启用敏感性分析后，FinCalc 会自动生成折现率与终值增长率的二维交叉矩阵，帮助你快速评估不同假设条件下的估值区间。

---

#### 2. WACC 加权平均资本成本

WACC（Weighted Average Cost of Capital）是 DCF 估值中确定折现率的关键输入。FinCalc 将其作为独立模块提供，方便单独计算。

**命令格式**

```bash
fincalc dcf --wacc --equity <权益资本> --debt <债务资本> --cost-equity <权益成本> --cost-debt <债务成本> [--tax-rate <税率>]
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--equity` | 权益资本（市值） | `1000` |
| `--debt` | 债务资本（账面价值） | `500` |
| `--cost-equity` | 权益资本成本（百分比） | `12` |
| `--cost-debt` | 债务资本成本（百分比） | `6` |
| `--tax-rate` | 企业所得税率（可选，默认 25%） | `25` |

**示例**

```bash
fincalc dcf --wacc --equity 1000 --debt 500 --cost-equity 12 --cost-debt 6
```

输出将展示权益权重、债务权重以及最终的 WACC 结果。

---

#### 3. 复利计算器

复利是世界第八大奇迹。FinCalc 的复利计算器支持一次性投资和定期定额投资两种模式。

**命令格式（一次性投资）**

```bash
fincalc compound --principal <本金> --rate <年利率> --years <年数> [--frequency <复利频率>]
```

**命令格式（定期定额投资）**

```bash
fincalc compound --regular --monthly <每月投入> --rate <年利率> --years <年数>
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--principal` | 初始本金 | `10000` |
| `--rate` | 年化利率（百分比） | `8` |
| `--years` | 投资年限 | `10` |
| `--frequency` | 复利频率：`yearly`/`quarterly`/`monthly`/`daily`（默认 yearly） | `monthly` |
| `--regular` | 启用定期定额模式（标志参数） | — |
| `--monthly` | 每月定投金额 | `500` |

**示例：一次性投资，按月复利**

```bash
fincalc compound --principal 10000 --rate 8 --years 10 --frequency monthly
```

**示例：每月定投 500 元，持续 20 年**

```bash
fincalc compound --regular --monthly 500 --rate 8 --years 20
```

---

#### 4. 投资组合分析

快速评估投资组合的风险与收益特征，涵盖多个核心指标。

**命令格式**

```bash
fincalc portfolio --returns <收益率列表> [--benchmark <基准收益率列表>] [--csv <CSV文件路径>]
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--returns` | 各期收益率（小数或百分比），逗号分隔 | `0.05,-0.02,0.03,0.08,-0.01,0.04` |
| `--benchmark` | 基准收益率列表（可选，用于计算相对指标） | `0.04,0.01,0.02,0.06,0.00,0.03` |
| `--csv` | 从 CSV 文件导入收益率数据（可选） | `returns.csv` |

**示例：直接输入收益率**

```bash
fincalc portfolio --returns 0.05,-0.02,0.03,0.08,-0.01,0.04
```

**输出指标**

- **年化收益率**：基于复合增长率计算
- **年化波动率**：收益率标准差的年化值
- **夏普比率**：风险调整后收益（无风险利率默认 2%）
- **最大回撤**：历史最大峰值到谷底的跌幅
- **VaR（95%）**：在 95% 置信水平下的最大可能损失
- **相关性矩阵**：多资产间的相关系数矩阵

---

#### 5. 贷款计算器

无论你是买房还是购车，FinCalc 都能帮你精确计算还款计划。

**命令格式**

```bash
fincalc loan --principal <贷款金额> --rate <年利率> --years <贷款年限> [--method <还款方式>]
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--principal` | 贷款总额 | `500000` |
| `--rate` | 年利率（百分比） | `4.9` |
| `--years` | 贷款年限 | `30` |
| `--method` | 还款方式：`equal-payment`（等额本息）/ `equal-principal`（等额本金），默认等额本息 | `equal-principal` |

**示例：50 万房贷，30 年，等额本息**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30
```

**示例：等额本金还款**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30 --method equal-principal
```

输出包含每月还款额、总利息、年度还款明细表，帮助你直观对比两种还款方式的差异。

---

#### 6. 税收计算器

计算资本利得税，并根据持有期限提供优化建议。

**命令格式**

```bash
fincalc tax --purchase <买入价格> --sale <卖出价格> --months <持有月数> [--tax-rate <税率>]
```

**参数说明**

| 参数 | 说明 | 示例 |
|------|------|------|
| `--purchase` | 买入成本 | `10000` |
| `--sale` | 卖出收入 | `15000` |
| `--months` | 持有月数 | `24` |
| `--tax-rate` | 适用税率（可选，根据持有期自动匹配） | `20` |

**示例**

```bash
fincalc tax --purchase 10000 --sale 15000 --months 24
```

输出将展示资本利得金额、应纳税额、税后收益，以及不同持有期限下的税负对比分析。

---

### 设计思路与迭代规划

**设计哲学**

- **简约不简单**：命令行交互，参数直传，拒绝繁琐配置
- **专业可信赖**：计算逻辑严谨，输出格式清晰，结果可直接用于分析报告
- **渐进式增强**：从基础计算到高级分析，按需使用，不强制学习曲线

**技术架构**

```
fincalc/
├── cli/            # 命令行入口与参数解析
├── core/           # 核心计算引擎
│   ├── dcf.py      # DCF 估值与 WACC
│   ├── compound.py # 复利计算
│   ├── portfolio.py# 投资组合分析
│   ├── loan.py     # 贷款计算
│   └── tax.py      # 税收计算
├── utils/          # 工具函数（格式化、CSV 解析等）
└── output/         # 终端输出与表格渲染
```

**迭代规划**

- **v1.1**：新增 Monte Carlo 模拟模块，支持概率分布假设下的投资回报预测
- **v1.2**：新增期权定价模块（Black-Scholes 模型）
- **v2.0**：引入插件系统，支持用户自定义计算模块
- **v2.1**：新增图表导出功能（PNG / SVG），支持生成分析报告

---

### 贡献指南

欢迎任何形式的贡献！无论是 Bug 报告、功能建议还是代码提交。

**贡献流程**

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交改动：`git commit -m "feat: add your feature"`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

**代码规范**

- 遵循 PEP 8 编码规范
- 所有计算函数需附带单元测试
- 提交信息遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范

---

### 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 繁體中文

### 專案介紹

FinCalc 是一款**輕量級金融計算器命令列工具箱**，專為量化分析師、個人投資者和金融從業人員打造。只需一行命令，即可完成 DCF 估值、複利計算、投資組合分析、貸款規劃、稅收優化等常見金融計算任務。

**為什麼選擇 FinCalc？**

- **零依賴**：純 Python 實現，無需安裝任何第三方函式庫，`pip install` 即用
- **開箱即用**：互動式嚮導模式 + 命令列參數直傳，兩種方式任你選
- **專業輸出**：彩色終端輸出 + 表格化展示，數據一目了然
- **資料友善**：支援 CSV 資料匯入，輕鬆對接你的投資數據
- **跨平台**：Windows / macOS / Linux 全平台相容

---

### 核心特性

| 特性 | 說明 |
|------|------|
| **DCF 估值模型** | 自由現金流折現估值、WACC 加權平均資本成本計算、敏感性分析矩陣 |
| **複利計算器** | 單利 / 複利計算、定期定額投資回報模擬 |
| **投資組合分析** | 收益率、波動率、夏普比率、最大回撤、VaR、相關性矩陣 |
| **貸款計算器** | 等額本息 / 等額本金雙模式、年度還款明細表 |
| **稅收計算器** | 資本利得稅計算、持有期優化對比建議 |
| **WACC 計算** | 加權平均資本成本獨立計算模組 |

---

### 快速開始

**安裝**

```bash
pip install fincalc
```

**驗證安裝**

```bash
fincalc --version
```

**互動式嚮導**

```bash
fincalc
```

執行後會進入互動式嚮導模式，按照提示選擇功能模組並輸入參數即可。

---

### 詳細使用指南

#### 1. DCF 估值模型

DCF（Discounted Cash Flow，自由現金流折現）模型是估值領域最經典的方法之一。FinCalc 提供了完整的 DCF 計算能力，包括基礎估值和敏感性分析。

**命令格式**

```bash
fincalc dcf --cash-flows <現金流列表> --discount-rate <折現率> [--terminal-growth <終值增長率>] [--sensitivity]
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--cash-flows` | 各期自由現金流，逗號分隔 | `100,120,140,160,180` |
| `--discount-rate` | 折現率（百分比） | `10` |
| `--terminal-growth` | 終值永續增長率（可選） | `2` |
| `--sensitivity` | 啟用敏感性分析矩陣（可選標誌） | — |

**範例：基礎 DCF 估值**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10
```

**範例：含敏感性分析的 DCF 估值**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10 --sensitivity
```

啟用敏感性分析後，FinCalc 會自動生成折現率與終值增長率的二維交叉矩陣，幫助你快速評估不同假設條件下的估值區間。

---

#### 2. WACC 加權平均資本成本

WACC（Weighted Average Cost of Capital）是 DCF 估值中確定折現率的關鍵輸入。FinCalc 將其作為獨立模組提供，方便單獨計算。

**命令格式**

```bash
fincalc dcf --wacc --equity <權益資本> --debt <債務資本> --cost-equity <權益成本> --cost-debt <債務成本> [--tax-rate <稅率>]
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--equity` | 權益資本（市值） | `1000` |
| `--debt` | 債務資本（帳面價值） | `500` |
| `--cost-equity` | 權益資本成本（百分比） | `12` |
| `--cost-debt` | 債務資本成本（百分比） | `6` |
| `--tax-rate` | 企業所得稅率（可選，預設 25%） | `25` |

**範例**

```bash
fincalc dcf --wacc --equity 1000 --debt 500 --cost-equity 12 --cost-debt 6
```

輸出將展示權益權重、債務權重以及最終的 WACC 結果。

---

#### 3. 複利計算器

複利是世界第八大奇蹟。FinCalc 的複利計算器支援一次性投資和定期定額投資兩種模式。

**命令格式（一次性投資）**

```bash
fincalc compound --principal <本金> --rate <年利率> --years <年數> [--frequency <複利頻率>]
```

**命令格式（定期定額投資）**

```bash
fincalc compound --regular --monthly <每月投入> --rate <年利率> --years <年數>
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--principal` | 初始本金 | `10000` |
| `--rate` | 年化利率（百分比） | `8` |
| `--years` | 投資年限 | `10` |
| `--frequency` | 複利頻率：`yearly`/`quarterly`/`monthly`/`daily`（預設 yearly） | `monthly` |
| `--regular` | 啟用定期定額模式（標誌參數） | — |
| `--monthly` | 每月定投金額 | `500` |

**範例：一次性投資，按月複利**

```bash
fincalc compound --principal 10000 --rate 8 --years 10 --frequency monthly
```

**範例：每月定投 500 元，持續 20 年**

```bash
fincalc compound --regular --monthly 500 --rate 8 --years 20
```

---

#### 4. 投資組合分析

快速評估投資組合的風險與收益特徵，涵蓋多個核心指標。

**命令格式**

```bash
fincalc portfolio --returns <收益率列表> [--benchmark <基準收益率列表>] [--csv <CSV檔案路徑>]
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--returns` | 各期收益率（小數或百分比），逗號分隔 | `0.05,-0.02,0.03,0.08,-0.01,0.04` |
| `--benchmark` | 基準收益率列表（可選，用於計算相對指標） | `0.04,0.01,0.02,0.06,0.00,0.03` |
| `--csv` | 從 CSV 檔案匯入收益率數據（可選） | `returns.csv` |

**範例：直接輸入收益率**

```bash
fincalc portfolio --returns 0.05,-0.02,0.03,0.08,-0.01,0.04
```

**輸出指標**

- **年化收益率**：基於複合增長率計算
- **年化波動率**：收益率標準差的年化值
- **夏普比率**：風險調整後收益（無風險利率預設 2%）
- **最大回撤**：歷史最大峰值到谷底的跌幅
- **VaR（95%）**：在 95% 信賴水準下的最大可能損失
- **相關性矩陣**：多資產間的相關係數矩陣

---

#### 5. 貸款計算器

無論你是購房還是購車，FinCalc 都能幫你精確計算還款計劃。

**命令格式**

```bash
fincalc loan --principal <貸款金額> --rate <年利率> --years <貸款年限> [--method <還款方式>]
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--principal` | 貸款總額 | `500000` |
| `--rate` | 年利率（百分比） | `4.9` |
| `--years` | 貸款年限 | `30` |
| `--method` | 還款方式：`equal-payment`（等額本息）/ `equal-principal`（等額本金），預設等額本息 | `equal-principal` |

**範例：50 萬房貸，30 年，等額本息**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30
```

**範例：等額本金還款**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30 --method equal-principal
```

輸出包含每月還款額、總利息、年度還款明細表，幫助你直觀對比兩種還款方式的差異。

---

#### 6. 稅收計算器

計算資本利得稅，並根據持有期限提供優化建議。

**命令格式**

```bash
fincalc tax --purchase <買入價格> --sale <賣出價格> --months <持有月數> [--tax-rate <稅率>]
```

**參數說明**

| 參數 | 說明 | 範例 |
|------|------|------|
| `--purchase` | 買入成本 | `10000` |
| `--sale` | 賣出收入 | `15000` |
| `--months` | 持有月數 | `24` |
| `--tax-rate` | 適用稅率（可選，根據持有期自動匹配） | `20` |

**範例**

```bash
fincalc tax --purchase 10000 --sale 15000 --months 24
```

輸出將展示資本利得金額、應納稅額、稅後收益，以及不同持有期限下的稅負對比分析。

---

### 設計思路與迭代規劃

**設計哲學**

- **簡約不簡單**：命令列互動，參數直傳，拒絕繁瑣配置
- **專業可信賴**：計算邏輯嚴謹，輸出格式清晰，結果可直接用於分析報告
- **漸進式增強**：從基礎計算到進階分析，按需使用，不強制學習曲線

**技術架構**

```
fincalc/
├── cli/            # 命令列入口與參數解析
├── core/           # 核心計算引擎
│   ├── dcf.py      # DCF 估值與 WACC
│   ├── compound.py # 複利計算
│   ├── portfolio.py# 投資組合分析
│   ├── loan.py     # 貸款計算
│   └── tax.py      # 稅收計算
├── utils/          # 工具函數（格式化、CSV 解析等）
└── output/         # 終端輸出與表格渲染
```

**迭代規劃**

- **v1.1**：新增 Monte Carlo 模擬模組，支援機率分佈假設下的投資回報預測
- **v1.2**：新增選權定價模組（Black-Scholes 模型）
- **v2.0**：引入外掛系統，支援使用者自訂計算模組
- **v2.1**：新增圖表匯出功能（PNG / SVG），支援生成分析報告

---

### 貢獻指南

歡迎任何形式的貢獻！無論是 Bug 回報、功能建議還是程式碼提交。

**貢獻流程**

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature`
3. 提交變更：`git commit -m "feat: add your feature"`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

**程式碼規範**

- 遵循 PEP 8 編碼規範
- 所有計算函數需附帶單元測試
- 提交訊息遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範

---

### 開源協議

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## English

### Project Overview

FinCalc is a **lightweight financial calculator toolbox for the command line**, designed for quantitative analysts, individual investors, and finance professionals. With a single command, you can perform DCF valuations, compound interest calculations, portfolio analysis, loan planning, tax optimization, and more.

**Why FinCalc?**

- **Zero Dependencies**: Pure Python implementation with no third-party libraries. Just `pip install` and go.
- **Ready to Use**: Interactive wizard mode + direct CLI arguments. Pick whichever suits your workflow.
- **Professional Output**: Colorized terminal output with tabular formatting for crystal-clear data presentation.
- **Data-Friendly**: Import return data from CSV files and seamlessly integrate with your existing datasets.
- **Cross-Platform**: Fully compatible with Windows, macOS, and Linux.

---

### Core Features

| Feature | Description |
|---------|-------------|
| **DCF Valuation Model** | Discounted cash flow valuation, WACC calculation, sensitivity analysis matrix |
| **Compound Interest Calculator** | Simple / compound interest, periodic investment (DCA) return simulation |
| **Portfolio Analysis** | Return, volatility, Sharpe ratio, max drawdown, VaR, correlation matrix |
| **Loan Calculator** | Equal installment / equal principal modes with annual repayment schedules |
| **Tax Calculator** | Capital gains tax computation with holding period optimization comparison |
| **WACC Calculator** | Standalone weighted average cost of capital computation module |

---

### Quick Start

**Installation**

```bash
pip install fincalc
```

**Verify Installation**

```bash
fincalc --version
```

**Interactive Wizard**

```bash
fincalc
```

This launches the interactive wizard mode. Simply follow the prompts to select a module and enter your parameters.

---

### Detailed Usage Guide

#### 1. DCF Valuation Model

The DCF (Discounted Cash Flow) model is one of the most fundamental valuation methodologies in finance. FinCalc provides full DCF computation capabilities, including base valuation and sensitivity analysis.

**Command Format**

```bash
fincalc dcf --cash-flows <cash_flow_list> --discount-rate <rate> [--terminal-growth <rate>] [--sensitivity]
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--cash-flows` | Free cash flows per period, comma-separated | `100,120,140,160,180` |
| `--discount-rate` | Discount rate (percentage) | `10` |
| `--terminal-growth` | Terminal growth rate (optional) | `2` |
| `--sensitivity` | Enable sensitivity analysis matrix (flag) | — |

**Example: Basic DCF Valuation**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10
```

**Example: DCF with Sensitivity Analysis**

```bash
fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10 --sensitivity
```

When sensitivity analysis is enabled, FinCalc automatically generates a two-dimensional cross matrix of discount rates vs. terminal growth rates, helping you quickly assess valuation ranges under different assumptions.

---

#### 2. WACC (Weighted Average Cost of Capital)

WACC is a critical input for determining the discount rate in DCF valuations. FinCalc exposes it as a standalone module for convenient independent computation.

**Command Format**

```bash
fincalc dcf --wacc --equity <equity_value> --debt <debt_value> --cost-equity <cost> --cost-debt <cost> [--tax-rate <rate>]
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--equity` | Equity capital (market value) | `1000` |
| `--debt` | Debt capital (book value) | `500` |
| `--cost-equity` | Cost of equity (percentage) | `12` |
| `--cost-debt` | Cost of debt (percentage) | `6` |
| `--tax-rate` | Corporate tax rate (optional, default 25%) | `25` |

**Example**

```bash
fincalc dcf --wacc --equity 1000 --debt 500 --cost-equity 12 --cost-debt 6
```

The output displays the equity weight, debt weight, and the resulting WACC figure.

---

#### 3. Compound Interest Calculator

Compound interest is the eighth wonder of the world. FinCalc's compound calculator supports both lump-sum investment and periodic investment (DCA) modes.

**Command Format (Lump-Sum Investment)**

```bash
fincalc compound --principal <amount> --rate <annual_rate> --years <num_years> [--frequency <compounding_freq>]
```

**Command Format (Periodic Investment)**

```bash
fincalc compound --regular --monthly <amount> --rate <annual_rate> --years <num_years>
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--principal` | Initial principal | `10000` |
| `--rate` | Annual interest rate (percentage) | `8` |
| `--years` | Investment horizon in years | `10` |
| `--frequency` | Compounding frequency: `yearly`/`quarterly`/`monthly`/`daily` (default: yearly) | `monthly` |
| `--regular` | Enable periodic investment mode (flag) | — |
| `--monthly` | Monthly contribution amount | `500` |

**Example: Lump-Sum Investment with Monthly Compounding**

```bash
fincalc compound --principal 10000 --rate 8 --years 10 --frequency monthly
```

**Example: Monthly DCA of $500 for 20 Years**

```bash
fincalc compound --regular --monthly 500 --rate 8 --years 20
```

---

#### 4. Portfolio Analysis

Quickly evaluate the risk-return profile of your investment portfolio with a comprehensive set of metrics.

**Command Format**

```bash
fincalc portfolio --returns <return_list> [--benchmark <benchmark_list>] [--csv <csv_file_path>]
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--returns` | Period returns (decimal or percentage), comma-separated | `0.05,-0.02,0.03,0.08,-0.01,0.04` |
| `--benchmark` | Benchmark returns (optional, for relative metrics) | `0.04,0.01,0.02,0.06,0.00,0.03` |
| `--csv` | Import return data from CSV file (optional) | `returns.csv` |

**Example: Direct Return Input**

```bash
fincalc portfolio --returns 0.05,-0.02,0.03,0.08,-0.01,0.04
```

**Output Metrics**

- **Annualized Return**: Based on compound annual growth rate (CAGR)
- **Annualized Volatility**: Annualized standard deviation of returns
- **Sharpe Ratio**: Risk-adjusted return (risk-free rate defaults to 2%)
- **Maximum Drawdown**: Largest peak-to-trough decline in history
- **VaR (95%)**: Maximum potential loss at 95% confidence level
- **Correlation Matrix**: Correlation coefficients across multiple assets

---

#### 5. Loan Calculator

Whether you are buying a home or a car, FinCalc helps you calculate the exact repayment schedule.

**Command Format**

```bash
fincalc loan --principal <loan_amount> --rate <annual_rate> --years <loan_term> [--method <repayment_method>]
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--principal` | Total loan amount | `500000` |
| `--rate` | Annual interest rate (percentage) | `4.9` |
| `--years` | Loan term in years | `30` |
| `--method` | Repayment method: `equal-payment` (fixed installment) / `equal-principal` (fixed principal), default: equal-payment | `equal-principal` |

**Example: $500K Mortgage, 30 Years, Equal Installment**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30
```

**Example: Equal Principal Repayment**

```bash
fincalc loan --principal 500000 --rate 4.9 --years 30 --method equal-principal
```

The output includes monthly payment amounts, total interest paid, and an annual repayment schedule, making it easy to compare the two repayment methods side by side.

---

#### 6. Tax Calculator

Compute capital gains tax and receive holding period optimization suggestions.

**Command Format**

```bash
fincalc tax --purchase <buy_price> --sale <sell_price> --months <holding_months> [--tax-rate <rate>]
```

**Parameter Reference**

| Parameter | Description | Example |
|-----------|-------------|---------|
| `--purchase` | Purchase cost basis | `10000` |
| `--sale` | Sale proceeds | `15000` |
| `--months` | Holding period in months | `24` |
| `--tax-rate` | Applicable tax rate (optional, auto-matched by holding period) | `20` |

**Example**

```bash
fincalc tax --purchase 10000 --sale 15000 --months 24
```

The output displays the capital gain amount, tax liability, after-tax return, and a comparative analysis of tax burdens under different holding periods.

---

### Design Philosophy & Roadmap

**Design Principles**

- **Simple Yet Powerful**: CLI-driven with direct argument passing. No bloated configuration files.
- **Professional & Reliable**: Rigorous computation logic with clean output formatting. Results are ready for inclusion in analytical reports.
- **Progressive Enhancement**: Start with basic calculations and scale up to advanced analysis. No forced learning curve.

**Technical Architecture**

```
fincalc/
├── cli/            # CLI entry point & argument parsing
├── core/           # Core computation engine
│   ├── dcf.py      # DCF valuation & WACC
│   ├── compound.py # Compound interest
│   ├── portfolio.py# Portfolio analysis
│   ├── loan.py     # Loan calculations
│   └── tax.py      # Tax calculations
├── utils/          # Utilities (formatting, CSV parsing, etc.)
└── output/         # Terminal output & table rendering
```

**Roadmap**

- **v1.1**: Monte Carlo simulation module for probabilistic investment return forecasting
- **v1.2**: Options pricing module (Black-Scholes model)
- **v2.0**: Plugin system for user-defined calculation modules
- **v2.1**: Chart export (PNG / SVG) and automated report generation

---

### Contributing

Contributions of all kinds are welcome! Whether it is a bug report, feature suggestion, or code submission.

**How to Contribute**

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Submit a **Pull Request**

**Code Standards**

- Follow PEP 8 coding conventions
- All computation functions must include unit tests
- Commit messages should follow the [Conventional Commits](https://www.conventionalcommits.org/) specification

---

### License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```
