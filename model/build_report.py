"""Build Apple-style Chinese HTML report from outputs/report_bundle.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pct(x: float, digits: int = 1) -> str:
    return f"{x * 100:.{digits}f}%"


def cny(x: float) -> str:
    if abs(x) >= 10000:
        return f"¥{x:,.0f}"
    return f"¥{x:,.2f}"


def ratio(x: float) -> str:
    return f"{x:.2f}:1"


def load_bundle() -> dict:
    with (ROOT / "outputs" / "report_bundle.json").open(encoding="utf-8") as f:
        return json.load(f)


def rows_html(rows: list[dict]) -> str:
    body = []
    for r in rows:
        body.append(
            "<tr>"
            f"<td>{r['year']}</td>"
            f"<td class='num'>{r['paying_end']}</td>"
            f"<td class='num'>{cny(r['revenue_cny'])}</td>"
            f"<td class='num'>{cny(r['gross_profit_cny'])}</td>"
            f"<td class='num'>{cny(r['opex_cny'])}</td>"
            f"<td class='num'>{cny(r['ebitda_cny'])}</td>"
            f"<td class='num'>{cny(r['cash_end_cny'])}</td>"
            "</tr>"
        )
    return "\n".join(body)


def ranking_html(ranking: list[dict]) -> str:
    lines = []
    for i, r in enumerate(ranking, 1):
        lines.append(
            "<tr>"
            f"<td>{i}</td>"
            f"<td><strong>{r['name']}</strong><br><span class='small'>{r['one_liner']}</span></td>"
            f"<td class='num'>{r['weighted_score']:.3f}</td>"
            f"<td class='num'>{r['scores']['compliance']:.1f}</td>"
            f"<td class='num'>{r['scores']['hours_fit']:.1f}</td>"
            "</tr>"
        )
    return "\n".join(lines)


def roi_html(path: list[dict]) -> str:
    lines = []
    for r in path:
        lines.append(
            "<tr>"
            f"<td>第{r['year']}年</td>"
            f"<td class='num'>{pct(r['cum_roi'])}</td>"
            f"<td class='num'>{pct(r['annualized'])}</td>"
            f"<td class='num'>{cny(r['extractable_cny'])}</td>"
            "</tr>"
        )
    return "\n".join(lines)


def build_html(b: dict) -> str:
    sel = b["selected"]
    inv = b["investment"]
    ue = b["unit_economics"]["base"]
    mkt = b["market"]
    fin = b["financials"]["base"]
    cap = b["capital_plan"]
    fx = b["fx"]
    meta = b["meta"]
    kelly = inv["kelly"]
    sc = inv["scenarios_deterministic"]
    css = (ROOT / "report" / "assets" / "report.css").read_text(encoding="utf-8")

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>MarketPulse AI — 商业机会挖掘与分析报告</title>
  <style>
{css}
  </style>
</head>
<body>
  <div class="page">
    <header class="hero">
      <p class="eyebrow">商业机会挖掘与分析报告 · {meta['report_date']}</p>
      <p class="brand">MarketPulse AI</p>
      <h1>零人工股市素养与客观仪表盘：可执行的精益无人公司方案</h1>
      <p class="lede">
        锚定谷歌热词「{meta['keyword']}」，在合规边界内重新甄选最优全线上服务。
        一人、每周 ≤{meta['founder_hours_per_week']} 小时、纯自有资金、全 AI 员工。
        全部硬数字由 Python 模型重算，可复现、可审计。
      </p>
      <div class="cta-row">
        <a class="pill" href="#investment">查看风险调整回报与 Kelly</a>
        <a class="pill ghost" href="#method">方法论与数据源</a>
      </div>
      <div class="metric-strip">
        <div class="metric">
          <div class="label">胜率（实现口径）</div>
          <div class="value">{pct(inv['win_rate'])}</div>
          <div class="sub">5 年内现金回收 ≥ 投入</div>
        </div>
        <div class="metric">
          <div class="label">盈亏比 b</div>
          <div class="value">{inv['payoff_ratio_b']:.2f}</div>
          <div class="sub">赢时均值 / 亏时均值</div>
        </div>
        <div class="metric">
          <div class="label">期望年化（E[MOIC]）</div>
          <div class="value">{pct(inv['expected_ann_return'])}</div>
          <div class="sub">风险调整后 {pct(inv['risk_adjusted_ann_return'])}</div>
        </div>
        <div class="metric">
          <div class="label">半 Kelly（¥100 万）</div>
          <div class="value">{cny(kelly['half_kelly_stake_cny'])}</div>
          <div class="sub">f*={pct(kelly['f_star'])} · 全 Kelly {cny(kelly['optimal_stake_cny'])}</div>
        </div>
      </div>
      <div class="notice">
        <strong>口径与合规声明：</strong>
        回报一律采用「现金实现/拿到钱」口径；失败或无提取现金计 0。
        本产品与本报告<strong>不构成投资建议</strong>，不做荐股与买卖信号。
        不确定项已标注；法律意见须由具备资质的人类专业者出具。
        汇率假设 USD/CNY={fx['usd_cny']}（{fx['as_of']}，{fx['source']}）。
      </div>
    </header>

    <section id="exec">
      <p class="eyebrow">01 · Executive Summary</p>
      <h2>执行摘要</h2>
      <p class="section-lede">
        选定方案 <strong>{sel['name']}</strong>（综合分 {sel['weighted_score']:.3f}）：
        {sel['one_liner']}
      </p>
      <div class="grid-2">
        <div class="panel">
          <h3>给用户的价值</h3>
          <p>用可验证的客观指标与结构化素养内容，降低信息过载与认知负担；明确告诉用户「这里没有买卖指令」，减少被误导的风险。</p>
        </div>
        <div class="panel">
          <h3>给公司的约束</h3>
          <p>无人公司：采集→生成→计费→客服→运维全软件化。创始人只做架构、合规审计与重大故障，日常运营人时目标为 0。</p>
        </div>
      </div>
      <ul>
        <li><strong>定价（CNY）</strong>：基础版 {cny(sel['product']['plans']['basic_cny_month'])}/月 · 专业版 {cny(sel['product']['plans']['pro_cny_month'])}/月；混合 ARPU {cny(ue['arpu_month_cny'])}/月。</li>
        <li><strong>单元经济（基准）</strong>：LTV {cny(ue['ltv_cny'])} · CAC {cny(ue['cac_cny'])} · LTV/CAC {ue['ltv_cac']:.2f} · 回本 {ue['payback_months']:.1f} 个月。</li>
        <li><strong>精益注资</strong>：基准情景累计自有资金 {cny(cap['planned_inject_base_cny'])}；半 Kelly 建议 {cny(cap['recommended_commit_cny'])}（计划相对半 Kelly 超配 {cny(cap['oversize_vs_half_kelly_cny'])}，须明示集中度风险）。</li>
        <li><strong>期望 MOIC</strong>：{inv['expected_moic']:.3f}×（蒙特卡洛 n={inv['n_sims']}，种子 {inv['seed']}）。</li>
      </ul>
    </section>

    <section id="keyword">
      <p class="eyebrow">02 · Source Hot Keyword</p>
      <h2>源热词溯源</h2>
      <p class="section-lede">主题锚点来自采集快照；搜索量不作财务硬输入。</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>字段</th><th>值</th><th>说明</th></tr></thead>
          <tbody>
            <tr><td>源热词</td><td>stock markets</td><td>need.txt · 采集 {sel['keyword_snapshot']['source']}</td></tr>
            <tr><td>搜索量</td><td>{sel['keyword_snapshot']['search_volume']:,}</td><td>快照不可公开精确复原</td></tr>
            <tr><td>增长</td><td>+{sel['keyword_snapshot']['growth_pct']}%</td><td>同快照</td></tr>
            <tr><td>地区 / 类目</td><td>{sel['keyword_snapshot']['region']} / {sel['keyword_snapshot']['category']}</td><td>信息型意图 {sel['keyword_snapshot']['intent_score']}/10</td></tr>
            <tr><td>采集时间</td><td>{meta['keyword_snapshot_date']}</td><td>报告日 {meta['report_date']}</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="selection">
      <p class="eyebrow">03 · Opportunity Selection</p>
      <h2>机会甄选与排名</h2>
      <p class="section-lede">
        强制过滤：合规（compliance≥6）、可自动化、一人周 20 小时可建 MVP、符合公序良俗。
        「买卖信号/荐股」因合规失败被淘汰。
      </p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>排名</th><th>机会</th><th class="num">综合分</th>
              <th class="num">合规</th><th class="num">工时拟合</th>
            </tr>
          </thead>
          <tbody>
            {ranking_html(b['ranking'])}
          </tbody>
        </table>
      </div>
      <p class="small">权重：可执行 ROI 18% · 合规 20% · 自动化 15% · 获客软件化 12% · 单位经济 15% · 护城河 10% · 工时拟合 10%。详见 <span class="mono">outputs/opportunity_ranking.json</span>。</p>
    </section>

    <section id="problem">
      <p class="eyebrow">04 · Problem &amp; Solution</p>
      <h2>问题与方案</h2>
      <div class="grid-2">
        <div class="panel">
          <h3>问题</h3>
          <p>散户面对海量行情与观点内容，难区分「事实、机制、观点、建议」。旧方案用「信号」承诺时机，既难合规，也易伤害用户。</p>
        </div>
        <div class="panel">
          <h3>方案：MarketPulse Atlas</h3>
          <p>每日自动素养微课 + 客观市场仪表盘（广度、波动等描述性指标）+ 带出处的新闻/披露摘要。只解释机制与呈现事实，不下单指令。</p>
        </div>
      </div>
      <ul>
        <li>客观仪表盘：上涨/下跌家数、波动率等公开可复核序列</li>
        <li>素养微课：市场机制、术语、风险概念；测验反馈</li>
        <li>事实摘要：标题级结构化摘要 + 原文链接</li>
        <li>明确不做：个股推荐、买卖点、个性化组合建议、收益承诺</li>
      </ul>
    </section>

    <section id="compliance">
      <p class="eyebrow">05 · Compliance Boundary</p>
      <h2>合规边界</h2>
      <p class="section-lede">依据美国 Advisers Act 出版商排除与 Lowe v. SEC 精神：内容须非个性化、真诚中立、一般且定期。数字化定制仍有被重新定性风险（SEC IA-6050）。</p>
      <div class="grid-2">
        <div class="panel">
          <h3>必须做</h3>
          <p>{" · ".join(sel['compliance']['must_do'])}</p>
        </div>
        <div class="panel">
          <h3>绝不能做</h3>
          <p>{" · ".join(sel['compliance']['must_not'])}</p>
        </div>
      </div>
      <p class="small">本报告不构成法律意见；上线前须律师复核。</p>
    </section>

    <section id="market">
      <p class="eyebrow">06 · Market</p>
      <h2>市场分析（漏斗定义）</h2>
      <p class="section-lede">{mkt['method']}</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>层级</th><th class="num">金额（CNY/年）</th><th>依据</th></tr></thead>
          <tbody>
            <tr><td>TAM</td><td class="num">{cny(mkt['tam_cny'])}</td><td>ICI &gt;1.25 亿投资者 × 意愿率 {pct(mkt['tam_willingness_rate'])} × 年 ARPU {cny(mkt['tam_arpu_cny_year'])}（意愿率/ARPU 为模型假设）</td></tr>
            <tr><td>SAM</td><td class="num">{cny(mkt['sam_cny'])}</td><td>TAM × {pct(mkt['sam_share_of_tam'])}（素养+客观仪表盘细分）</td></tr>
            <tr><td>SOM（5年）</td><td class="num">{cny(mkt['som_y5_cny'])}</td><td>SAM × {pct(mkt['som_share_of_sam_y5'], 2)}（精益可获份额，偏保守）</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small">投资者基数出处：ICI 2025 Investment Company Fact Book（&gt;125 million US retail investors）。旧稿「1.5 亿 + Statista 2023」已纠正。</p>
    </section>

    <section id="product">
      <p class="eyebrow">07 · Product</p>
      <h2>产品与定价</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>套餐</th><th class="num">月费</th><th>占比假设</th><th>内容</th></tr></thead>
          <tbody>
            <tr><td>基础版</td><td class="num">{cny(sel['product']['plans']['basic_cny_month'])}</td><td>{pct(sel['product']['plans']['basic_share'],0)}</td><td>每日微课 + 基础仪表盘</td></tr>
            <tr><td>专业版</td><td class="num">{cny(sel['product']['plans']['pro_cny_month'])}</td><td>{pct(sel['product']['plans']['pro_share'],0)}</td><td>完整客观指标 + 事实摘要归档 + 导出</td></tr>
          </tbody>
        </table>
      </div>
      <p>7 天试用，付费转化假设 {pct(sel['product']['trial_to_paid'],0)}（保守）。毛利率假设 {pct(sel['product']['gross_margin'],0)}。</p>
    </section>

    <section id="ops">
      <p class="eyebrow">08 · Zero-Human Ops</p>
      <h2>无人公司运营系统</h2>
      <p class="section-lede">每一环：工具、触发器、人时=0、失败兜底。</p>
      <div class="flow">
        <div class="step">SEO/内容自动生产</div><span class="arrow">→</span>
        <div class="step">Stripe 自助订阅</div><span class="arrow">→</span>
        <div class="step">定时生成与推送</div><span class="arrow">→</span>
        <div class="step">FAQ 机器人客服</div><span class="arrow">→</span>
        <div class="step">计费与催收</div><span class="arrow">→</span>
        <div class="step">观测告警</div>
      </div>
      <ul>
        <li><strong>获客</strong>：程序化生成素养长文/术语页（需人工抽检策略，非日常编辑）</li>
        <li><strong>数据</strong>：公开行情/广度接口自动入库</li>
        <li><strong>交付</strong>：批处理 LLM（低成本模型）+ 模板校验 + 置信度门禁</li>
        <li><strong>客服</strong>：知识库机器人；升级工单仅邮件异步</li>
        <li><strong>运维</strong>：Serverless + 监控告警；创始人周 ≤20h 只处理 P0</li>
      </ul>
    </section>

    <section id="unit">
      <p class="eyebrow">09 · Unit Economics</p>
      <h2>单元经济学（基准）</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>指标</th><th class="num">数值</th><th>公式/说明</th></tr></thead>
          <tbody>
            <tr><td>ARPU（月）</td><td class="num">{cny(ue['arpu_month_cny'])}</td><td>套餐加权</td></tr>
            <tr><td>月 churn</td><td class="num">{pct(ue['monthly_churn'])}</td><td>B2C SaaS 中位附近偏保守</td></tr>
            <tr><td>生命周期</td><td class="num">{ue['lifetime_months']:.1f} 月</td><td>1 / churn</td></tr>
            <tr><td>LTV</td><td class="num">{cny(ue['ltv_cny'])}</td><td>ARPU × 寿命 × 毛利率</td></tr>
            <tr><td>CAC</td><td class="num">{cny(ue['cac_cny'])}</td><td>SEO+广告混合，拒绝旧稿过低 CAC</td></tr>
            <tr><td>LTV/CAC</td><td class="num">{ue['ltv_cac']:.2f}</td><td>健康线 ≥3</td></tr>
            <tr><td>回本周期</td><td class="num">{ue['payback_months']:.1f} 月</td><td>CAC / (ARPU×毛利率)</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="financials">
      <p class="eyebrow">10 · Five-Year Financials</p>
      <h2>五年财务（基准情景 · CNY）</h2>
      <p class="section-lede">确定性运营路径：若增长与费用假设成立，现金呈 J 曲线后转正。这不是概率期望。</p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>年</th><th class="num">付费用户</th><th class="num">收入</th>
              <th class="num">毛利</th><th class="num">运营支出</th>
              <th class="num">EBITDA</th><th class="num">期末现金</th>
            </tr>
          </thead>
          <tbody>
            {rows_html(fin['rows'])}
          </tbody>
        </table>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>情景</th><th class="num">累计投入</th><th class="num">Y5 可提取现金</th><th class="num">5年 ROI</th><th class="num">5年年化</th><th class="num">Y5 付费</th></tr></thead>
          <tbody>
            <tr><td>悲观</td><td class="num">{cny(sc['bear']['total_invested_cny'])}</td><td class="num">{cny(sc['bear']['y5_extractable_cash_cny'])}</td><td class="num">{pct(sc['bear']['realized_roi_5y'])}</td><td class="num">{pct(sc['bear']['realized_cagr_5y'])}</td><td class="num">{sc['bear']['y5_paying']}</td></tr>
            <tr><td>基准</td><td class="num">{cny(sc['base']['total_invested_cny'])}</td><td class="num">{cny(sc['base']['y5_extractable_cash_cny'])}</td><td class="num">{pct(sc['base']['realized_roi_5y'])}</td><td class="num">{pct(sc['base']['realized_cagr_5y'])}</td><td class="num">{sc['base']['y5_paying']}</td></tr>
            <tr><td>乐观</td><td class="num">{cny(sc['bull']['total_invested_cny'])}</td><td class="num">{cny(sc['bull']['y5_extractable_cash_cny'])}</td><td class="num">{pct(sc['bull']['realized_roi_5y'])}</td><td class="num">{pct(sc['bull']['realized_cagr_5y'])}</td><td class="num">{sc['bull']['y5_paying']}</td></tr>
          </tbody>
        </table>
      </div>
      <p class="kicker">基准路径各年实现 ROI（若该年年末清算）：</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>持有期</th><th class="num">累计 ROI</th><th class="num">年化</th><th class="num">可提取现金</th></tr></thead>
          <tbody>{roi_html(b['roi_by_year']['base'])}</tbody>
        </table>
      </div>
    </section>

    <section id="investment">
      <p class="eyebrow">11 · Risk-Adjusted Returns &amp; Kelly</p>
      <h2>风险调整回报、胜率、盈亏比与 Kelly</h2>
      <p class="section-lede">
        蒙特卡洛结局树叠加在累计投入上：失败/僵尸/温和成功/强成功。
        种子 {inv['seed']}，模拟 {inv['n_sims']} 次。期望年化主披露为 (E[MOIC])^(1/5)-1。
      </p>
      <div class="grid-2">
        <div class="panel">
          <h3>核心投资指标</h3>
          <p>
            胜率 <strong>{pct(inv['win_rate'])}</strong> ·
            盈亏比 <strong>{inv['payoff_ratio_b']:.2f}:1</strong> ·
            期望 MOIC <strong>{inv['expected_moic']:.3f}×</strong><br/>
            期望年化 <strong>{pct(inv['expected_ann_return'])}</strong> ·
            风险调整年化 <strong>{pct(inv['risk_adjusted_ann_return'])}</strong><br/>
            <span class="small">风险调整 = 期望年化 − λ×下行偏差；λ=0.75（assumptions.yaml）</span>
          </p>
        </div>
        <div class="panel">
          <h3>¥100 万总风险资本 · Kelly</h3>
          <p>
            f* = p − (1−p)/b = <strong>{pct(kelly['f_star'])}</strong><br/>
            全 Kelly 仓位 <strong>{cny(kelly['optimal_stake_cny'])}</strong><br/>
            半 Kelly（建议） <strong>{cny(kelly['half_kelly_stake_cny'])}</strong><br/>
            精益计划注资 <strong>{cny(cap['planned_inject_base_cny'])}</strong>
            <span class="tag warn">相对半 Kelly 超配</span>
          </p>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>MOIC 分位</th><th class="num">P10</th><th class="num">P50</th><th class="num">P90</th></tr></thead>
          <tbody>
            <tr>
              <td>实现倍数</td>
              <td class="num">{inv['percentiles_moic']['p10']:.2f}×</td>
              <td class="num">{inv['percentiles_moic']['p50']:.2f}×</td>
              <td class="num">{inv['percentiles_moic']['p90']:.2f}×</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="small">
        实事求是：风险调整后年化为负，说明在保守失败率假设下，该机会更适合「小仓位试错 + 严格阶段门控」，
        而不是把 ¥100 万集中押注。路径年化均值（对右偏更苛刻）为 {pct(inv['expected_ann_return_path_mean'])}。
      </p>
    </section>

    <section id="gtm">
      <p class="eyebrow">12 · Go-To-Market</p>
      <h2>增长与获客</h2>
      <ul>
        <li>SEO：每日自动发布市场机制/术语长文（带免责声明与来源）</li>
        <li>产品主导增长：仪表盘截图与素养测验可分享，但禁止「荐股式」传播话术</li>
        <li>小额搜索广告验证关键词，严格 CAC 上限</li>
        <li>不做：自动刷评、误导性收益截图、未标注的投顾暗示</li>
      </ul>
    </section>

    <section id="competition">
      <p class="eyebrow">13 · Competition</p>
      <h2>竞争格局（公开价格带）</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>对象</th><th>价格带（约）</th><th>我们的差异</th></tr></thead>
          <tbody>
            <tr><td>Investopedia</td><td>核心免费；Academy 课程约 $99–$199</td><td>更强调每日客观仪表盘自动化与中文/双语交付潜力，而非百科体量</td></tr>
            <tr><td>TradingView</td><td>约 $13+/月起</td><td>我们不做图表交易工具，避开其护城河</td></tr>
            <tr><td>Seeking Alpha</td><td>Premium 约 $299/年</td><td>我们刻意不做个股观点评级，降低合规与误导风险</td></tr>
            <tr><td>Yahoo Finance Plus</td><td>约 $95+/年</td><td>我们聚焦素养+客观广度，而非综合门户</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small">价格来自 2026 年第三方评测汇总，上线前核官方页。不使用无据的「便宜 70%」表述。</p>
    </section>

    <section id="roadmap">
      <p class="eyebrow">14 · Roadmap</p>
      <h2>可检验阶段目标</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>阶段</th><th>目标</th><th>客观检验标准</th></tr></thead>
          <tbody>
            <tr><td>0–8 周</td><td>MVP</td><td>仪表盘+7 篇微课上线；支付跑通；律师合规初审完成</td></tr>
            <tr><td>3 个月</td><td>产品市场拟合信号</td><td>付费 ≥30；试用转化 ≥5%；月 churn ≤10%</td></tr>
            <tr><td>6 个月</td><td>内容飞轮</td><td>有机搜索贡献 ≥40% 注册；CAC ≤¥450</td></tr>
            <tr><td>12 个月</td><td>单元经济成立</td><td>付费 ≥150；LTV/CAC ≥3；运营可无人值守 ≥14 天</td></tr>
            <tr><td>24–36 个月</td><td>规模化或止损</td><td>达基准路径或触发止损（连续两季 LTV/CAC&lt;2 则收缩）</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="risks">
      <p class="eyebrow">15 · Risks</p>
      <h2>风险与对策</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>风险</th><th>对策</th></tr></thead>
          <tbody>
            <tr><td>被认定为投资顾问</td><td>产品红线代码化；内容审计；律师复核；不做个性化</td></tr>
            <tr><td>AI 事实错误</td><td>来源强制引用；低置信度不发布；抽检队列</td></tr>
            <tr><td>获客贵于假设</td><td>半 Kelly 限仓；CAC 熔断；加强 SEO</td></tr>
            <tr><td>大平台免费层挤压</td><td>深耕素养路径与可导出客观指标包</td></tr>
            <tr><td>单人关键人风险</td><td>文档与 runbook 自动化；基础设施即代码</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="method">
      <p class="eyebrow">16 · Methodology &amp; Sources</p>
      <h2>方法论与数据源</h2>
      <ul>
        <li>复现：<span class="mono">python -m model.run_all</span> → <span class="mono">outputs/</span>；再 <span class="mono">python -m model.build_report</span></li>
        <li>假设：<span class="mono">data/assumptions.yaml</span></li>
        <li>来源笔记：<span class="mono">research/sources.md</span></li>
        <li>测试：<span class="mono">python -m unittest model.tests.test_formulas</span></li>
      </ul>
      <p class="small">关键公开源：ICI 2025 Fact Book；Lowe v. SEC；SEC IA-6050；OpenAI 公开价；YCharts USD/CNY；B2C churn 行业汇总。详见 research/sources.md。</p>
    </section>

    <section id="audit">
      <p class="eyebrow">17 · Self-Criticism</p>
      <h2>复盘与自我批评（相对旧稿 need.txt）</h2>
      <ul>
        <li><strong>纠错：信号产品</strong> — 旧稿「技术信号」触碰投顾红线；本次否决并改选 Atlas。</li>
        <li><strong>纠错：自相矛盾 CAC/LTV</strong> — 旧稿同时出现 $15 与 $217；本次单一假设表驱动。</li>
        <li><strong>纠错：夸张留存</strong> — 旧稿「月留存 95%」脱离 B2C 常识；本次 churn 7%。</li>
        <li><strong>纠错：投资者基数</strong> — 「1.5 亿 Statista」改为 ICI &gt;1.25 亿并写清口径。</li>
        <li><strong>纠错：融资叙事</strong> — 改为纯自有资金精益创业与 Kelly 仓位管理。</li>
        <li><strong>仍不确定</strong> — 付费意愿率、SOM 份额、结局树概率均为模型假设，已进入敏感性/蒙特卡洛，而非伪装成历史事实。</li>
        <li><strong>自我革命</strong> — 风险调整年化为负：我们主动写明「不宜重仓」，而不是美化曲线。</li>
      </ul>
    </section>

    <footer>
      MarketPulse AI · 商业机会挖掘与分析报告 · 生成自 outputs/report_bundle.json ·
      货币 CNY · 融资模式 {meta['funding_mode']} · © 报告仅供决策参考
    </footer>
  </div>
</body>
</html>
"""


def main() -> None:
    bundle = load_bundle()
    html = build_html(bundle)
    out = ROOT / "report" / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
