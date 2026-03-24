---
name: finclaw-client-usage
description: "面向金融从业人员的 FinclawClient 使用说明，覆盖 Search/Stock/Sector/Funds/Indexes/Special 模块、参数类型与示例调用。"
---

# FinclawClient 使用 Skill

## 快速开始

安装（示例为当前目录 wheel 包）：
```bash
git clone git@github.com:YangSuoze/test-skill.git
cd test-skill
pip install ./finclaw_sdk-0.1.0-py3-none-any.whl
```

初始化最小可运行示例：

```python
from finclaw_sdk import FinclawClient

client = FinclawClient(
    base_url="http://103.219.92.158:37788",
    api_key="<YOUR_API_KEY>",
)

try:
    resp = client.industry_news_viewpoints(
        query="黄金行业未来一年景气度如何？",
        count=10,
    )
    print(resp)
finally:
    client.close()
```

## 通用使用规则（建议先看）

- 鉴权：`FinclawClient` 自动把 `api_key` 放到请求头 `x-api-key`。
- 调用风格：所有接口均为 `client.<method>(**kwargs)`。
- 时间格式有两套：
  - `YYYY-MM-DD`：行业分析、基金/指数行情、部分搜索接口。
  - `YYYYMMDD`：财务三表、日线/月线、异动板块等数据接口。
- 股票代码建议使用带交易所后缀格式：如 `600519.SH`。
- 若返回 `{"error":"api_not_allowed"}`，通常是当前 API Key 无该接口权限。

## 模块与方法速查

> 说明：以下参数类型来自接口文档 `http://103.219.92.158:37880/docs`，并与 `FinclawClient` 方法名对齐。

### 1) Search（行业资讯/观点）

- `client.industry_news_viewpoints(query: str, start_time: str | None = None, end_time: str | None = None, count: int = 10)`
  - 功能：行业新闻 + 行业观点 + 行情观点联合检索。
  - 参数：
    - `query`（必填，`str`）：用户问题。
    - `start_time`（可选，`str | None`）：开始时间，支持 `YYYY-MM-DD` 或 `YYYY-MM-DD HH:MM:SS`。
    - `end_time`（可选，`str | None`）：结束时间，支持 `YYYY-MM-DD` 或 `YYYY-MM-DD HH:MM:SS`。
    - `count`（可选，`int`，默认 `10`）：返回条数，范围 `[1, 50]`。

### 2) Stock（个股分析与财务数据）

- `client.single_stock_analysis(thscode: str, start_period: str | None = None, end_period: str | None = None, n_quarters: int = 12, dimensions: list[str] | None = None, custom_panels: dict[str, list[str]] | None = None)`
  - 功能：个股财务分析（盈利能力、成长性、偿债与流动性、运营效率、现金流质量等）。
  - 参数：
    - `thscode`（必填，`str`）：股票代码，如 `600519.SH`。
    - `start_period`（可选，`str | None`）：开始期间，如 `2022Q1` / `2022-03-31` / `20220331`。
    - `end_period`（可选，`str | None`）：结束期间，如 `2024Q4` / `2024-12-31` / `20241231`。
    - `n_quarters`（可选，`int`，默认 `12`）：未指定期间时，返回最近 N 个季度。
    - `dimensions`（可选，`list[str] | None`）：分析维度列表。
    - `custom_panels`（可选，`dict[str, list[str]] | None`）：自定义指标分组。

- `client.single_stock_market_daily_analysis(thscode: str, start_date: str | None = None, end_date: str | None = None, n_days: int = 120, trade_date: str | None = None)`
  - 功能：个股日线 + 估值分位分析。
  - 参数：
    - `thscode`（必填，`str`）：股票代码。
    - `start_date`（可选，`str | None`）：开始日期（`YYYY-MM-DD`）。
    - `end_date`（可选，`str | None`）：结束日期（`YYYY-MM-DD`）。
    - `n_days`（可选，`int`，默认 `120`）：未给开始/结束日期时使用。
    - `trade_date`（可选，`str | None`）：估值分位目标交易日（`YYYY-MM-DD`）。

- `client.income(ts_code: str, start_date: str | None = None, end_date: str | None = None, period: str | None = None)`
  - 功能：利润表数据查询。

- `client.cashflow(ts_code: str, start_date: str | None = None, end_date: str | None = None, period: str | None = None)`
  - 功能：现金流量表数据查询。

- `client.fina_mainbz(ts_code: str, period: str | None = None, start_date: str | None = None, end_date: str | None = None)`
  - 功能：主营业务构成查询。

- `client.balancesheet(ts_code: str, start_date: str | None = None, end_date: str | None = None, period: str | None = None)`
  - 功能：资产负债表查询。

- `client.top10_holders(ts_code: str)`
  - 功能：前十大股东查询。

- `client.top10_floatholders(...)`
  - 功能：流通股东相关查询。
  - 说明：该方法在当前 SDK 中存在，但在 `37880/docs` 文档中未展示参数 schema，实际可用参数以服务端权限与版本为准。

- `client.daily(ts_code: str | None = None, trade_date: str | None = None, start_date: str | None = None, end_date: str | None = None)`
  - 功能：个股历史日线。
  - 日期格式：`YYYYMMDD`。

- `client.monthly(ts_code: str | None = None, trade_date: str | None = None, start_date: str | None = None, end_date: str | None = None)`
  - 功能：个股历史月线。

- `client.stock_basic(ts_code: str | None = None, name: str | None = None, industry01: str | None = None, industry02: str | None = None, industry03: str | None = None)`
  - 功能：股票基础信息检索（可按名称/行业筛选）。

- `client.stk_managers(ts_code: str)`
  - 功能：上市公司管理层信息。

> `income/cashflow/fina_mainbz/balancesheet` 参数补充：
> - `ts_code`（必填，`str`）：股票代码。
> - `start_date`/`end_date`（可选，`str | None`）：公告日范围，通常为 `YYYYMMDD`。
> - `period`（可选，`str | None`）：报告期，如 `20171231`（年报）、`20170630`（半年报）、`20170930`（三季报）。

### 3) Sector（行业分析）

- `client.industry_crowding_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料", trade_date: str | None = None)`
  - 功能：申万行业拥挤度分析。

- `client.industry_leader_mktcap_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料", trade_date: str | None = None, top_n: int = 10)`
  - 功能：行业龙头（按市值）市场表现分析。

- `client.industry_leader_financial_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料", fin_period: str | None = None, top_n: int = 10)`
  - 功能：行业龙头（按市值）财务分析。

- `client.industry_market_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料", start_date: str | None = None, end_date: str | None = None)`
  - 功能：行业行情 K 线分析。

- `client.industry_financial_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料", start_period: str | None = None, end_period: str | None = None)`
  - 功能：行业整体财务分析（非单个龙头公司）。

- `client.industry_valuation_analysis(industry_level: str = "industry01", industry_name: str = "食品饮料")`
  - 功能：行业估值分析。

- `client.industry_knowledge_graph(category: str, include_raw: bool = False)`
  - 功能：行业研究知识图谱。

> 行业模块参数补充：
> - `industry_level`（`str`）：`industry01` / `industry02` / `industry03`。
> - `industry_name`（`str`）：行业名称，如“银行”“证券”“食品饮料”。
> - `trade_date`（`str | None`）：交易日，`YYYY-MM-DD`。
> - `fin_period`/`start_period`/`end_period`：财报期，支持 `2024Q4`、`2024-12-31`、`20241231`。

### 4) Funds（基金）

- `client.funds_info(query: str)`
  - 功能：基金基础信息查询。

- `client.funds_market(query: str, start_date: str | None = None, end_date: str | None = None, limit: int = 60)`
  - 功能：基金行情数据查询。
  - 参数说明：
    - `query`（必填，`str`）：基金关键词/代码。
    - `start_date`、`end_date`（可选，`str | None`）：`YYYY-MM-DD`。
    - `limit`（可选，`int`，默认 `60`）：返回条数，范围通常 `1~500`。

### 5) Indexes（指数）

- `client.indexes_info(query: str)`
  - 功能：指数基础信息查询。

- `client.indexes_market(query: str, start_date: str | None = None, end_date: str | None = None, limit: int = 60)`
  - 功能：指数行情数据查询。

### 6) Special（市场专题/异动）

- `client.market_report(report_type: str)`
  - 功能：大盘统计早报/午报/晚报。
  - 参数：`report_type`（必填，`str`），可选 `morning` / `noon` / `evening`。

- `client.anomaly_sector(trade_date: str)`
  - 功能：异动板块列表。
  - 参数：`trade_date`（必填，`str`），格式 `YYYYMMDD`。

- `client.anomaly_sector_analyze(trade_date: str, sector_name: str)`
  - 功能：指定异动板块深度分析。
  - 参数：
    - `trade_date`（必填，`str`）：`YYYYMMDD`。
    - `sector_name`（必填，`str`）：板块名称。

- `client.realtime_anomaly_stock()`
  - 功能：实时异动个股。
  - 参数：无。

## 常见调用模板

按行业做“资讯 + 行情 + 财务”组合分析：

```python
from finclaw_sdk import FinclawClient

with FinclawClient(base_url="http://103.219.92.158:37788", api_key="<YOUR_API_KEY>") as client:
    news = client.industry_news_viewpoints(query="医药行业当前投资机会", count=20)
    market = client.industry_market_analysis(
        industry_level="industry01",
        industry_name="医药生物",
        start_date="2025-01-01",
        end_date="2026-03-20",
    )
    financial = client.industry_financial_analysis(
        industry_level="industry01",
        industry_name="医药生物",
        start_period="2023Q1",
        end_period="2025Q4",
    )
```

## SDK 与文档版本差异（重要）

- 当前 `finclaw_sdk-0.1.0` 内含 `client.top10_floatholders(...)`，但 `37880/docs` 未公开其参数定义。
- `37880/docs` 还展示了 `stocks_cot_data`、`continuous_limit`、`limit_info` 等接口，但当前 SDK 未封装对应 `client.<method>`。
- 若你需要这些未封装接口，建议升级 SDK 或让开发同事在 `routes.py` 增加 endpoint 后再发布。

