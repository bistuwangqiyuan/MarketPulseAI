import fallback from "../../../data/market-snapshot.json";
import type { BreadthProxy, IndexQuote, MarketSnapshot } from "./types";

const YAHOO_CHART =
  "https://query1.finance.yahoo.com/v8/finance/chart";

const INDEX_META: Record<string, string> = {
  "^GSPC": "S&P 500",
  "^IXIC": "Nasdaq Composite",
  "^DJI": "Dow Jones",
  "^VIX": "CBOE VIX",
};

const BREADTH_SYMBOLS = [
  "SPY",
  "QQQ",
  "IWM",
  "DIA",
  "XLF",
  "XLK",
  "XLE",
  "XLV",
  "XLY",
  "XLP",
];

async function fetchYahooQuote(
  symbol: string,
): Promise<IndexQuote | null> {
  const url = `${YAHOO_CHART}/${encodeURIComponent(symbol)}?interval=1d&range=5d`;
  const res = await fetch(url, {
    headers: {
      "User-Agent": "MarketPulseAtlas/1.0 (educational; +https://marketpulse.ai)",
      Accept: "application/json",
    },
    next: { revalidate: 1800 },
  });
  if (!res.ok) return null;
  const data = (await res.json()) as {
    chart?: {
      result?: Array<{
        meta?: {
          regularMarketPrice?: number;
          previousClose?: number;
          chartPreviousClose?: number;
          currency?: string;
          symbol?: string;
        };
      }>;
    };
  };
  const meta = data.chart?.result?.[0]?.meta;
  if (!meta) return null;
  const price =
    typeof meta.regularMarketPrice === "number"
      ? meta.regularMarketPrice
      : null;
  const previousClose =
    typeof meta.previousClose === "number"
      ? meta.previousClose
      : typeof meta.chartPreviousClose === "number"
        ? meta.chartPreviousClose
        : null;
  let changePercent: number | null = null;
  if (price != null && previousClose != null && previousClose !== 0) {
    changePercent = ((price - previousClose) / previousClose) * 100;
  }
  return {
    symbol,
    name: INDEX_META[symbol] ?? symbol,
    price,
    changePercent,
    previousClose,
    currency: meta.currency ?? "USD",
    source: "Yahoo Finance chart API (delayed)",
  };
}

async function buildBreadth(): Promise<BreadthProxy | null> {
  const quotes = await Promise.all(
    BREADTH_SYMBOLS.map((s) => fetchYahooQuote(s)),
  );
  const valid = quotes.filter((q): q is IndexQuote => q != null);
  if (valid.length < 5) return null;

  const up: string[] = [];
  const down: string[] = [];
  let flat = 0;
  for (const q of valid) {
    if (q.changePercent == null) {
      flat += 1;
      continue;
    }
    if (q.changePercent > 0.05) up.push(q.symbol);
    else if (q.changePercent < -0.05) down.push(q.symbol);
    else flat += 1;
  }

  return {
    label: "ETF 样本涨跌家数（描述性代理，非官方广度）",
    up: up.length,
    down: down.length,
    flat,
    sampleSize: valid.length,
    symbolsUp: up,
    symbolsDown: down,
    note: "用代表性 ETF 当日涨跌方向计数，仅作市场宽度的简化描述，不是交易所官方 advance/decline。",
    source: "Yahoo Finance chart API (delayed)",
  };
}

function asFallback(message: string): MarketSnapshot {
  const snap = fallback as MarketSnapshot;
  return {
    ...snap,
    status: "fallback",
    message,
    asOf: snap.asOf,
  };
}

export async function getMarketSnapshot(): Promise<MarketSnapshot> {
  try {
    const indexSymbols = ["^GSPC", "^IXIC", "^DJI"] as const;
    const [indices, vix, breadth] = await Promise.all([
      Promise.all(indexSymbols.map((s) => fetchYahooQuote(s))),
      fetchYahooQuote("^VIX"),
      buildBreadth(),
    ]);

    const cleanIndices = indices.filter((q): q is IndexQuote => q != null);
    if (cleanIndices.length === 0) {
      return asFallback("实时源暂不可用，已展示最近成功快照（可能过期）。");
    }

    const degraded = cleanIndices.length < 3 || !vix || !breadth;
    return {
      asOf: new Date().toISOString(),
      delayed: true,
      status: degraded ? "degraded" : "live",
      message: degraded
        ? "部分指标未能刷新，已展示可用字段；缺失项标为暂不可用。"
        : undefined,
      indices: cleanIndices,
      vix,
      breadth,
      methodologyUrl: "/methodology",
    };
  } catch {
    return asFallback("市场数据请求失败，已降级为静态快照，请稍后重试。");
  }
}
