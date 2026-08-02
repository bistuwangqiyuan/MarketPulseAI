export type IndexQuote = {
  symbol: string;
  name: string;
  price: number | null;
  changePercent: number | null;
  previousClose: number | null;
  currency: string;
  source: string;
};

export type BreadthProxy = {
  label: string;
  up: number;
  down: number;
  flat: number;
  sampleSize: number;
  symbolsUp: string[];
  symbolsDown: string[];
  note: string;
  source: string;
};

export type MarketSnapshot = {
  asOf: string;
  delayed: boolean;
  status: "live" | "fallback" | "degraded";
  message?: string;
  indices: IndexQuote[];
  vix: IndexQuote | null;
  breadth: BreadthProxy | null;
  methodologyUrl: string;
};
