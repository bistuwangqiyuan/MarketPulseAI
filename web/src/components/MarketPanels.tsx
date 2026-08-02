import type { MarketSnapshot } from "@/lib/market/types";

function fmtPrice(n: number | null): string {
  if (n == null) return "暂不可用";
  return n.toLocaleString("en-US", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

function fmtPct(n: number | null): string {
  if (n == null) return "—";
  const sign = n > 0 ? "+" : "";
  return `${sign}${n.toFixed(2)}%`;
}

function pctColor(n: number | null): string {
  if (n == null) return "text-[var(--ink-tertiary)]";
  if (n > 0) return "text-[var(--good)]";
  if (n < 0) return "text-[var(--danger)]";
  return "text-[var(--ink-secondary)]";
}

export function MarketPanels({ data }: { data: MarketSnapshot }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <p className="text-[12px] font-semibold tracking-[0.08em] text-[var(--accent)] uppercase">
            Objective Dashboard
          </p>
          <h1 className="mt-1 text-[32px] font-bold tracking-tight">
            客观市场仪表盘
          </h1>
        </div>
        <div className="text-right text-[12.5px] text-[var(--ink-tertiary)]">
          <div>
            更新时间（UTC）：{new Date(data.asOf).toISOString().replace("T", " ").slice(0, 19)}
          </div>
          <div>
            状态：{data.status}
            {data.delayed ? " · 延迟行情" : ""}
          </div>
        </div>
      </div>

      {data.message ? (
        <div className="rounded-2xl border border-amber-200 bg-amber-50 px-4 py-3 text-[13px] text-amber-900">
          {data.message}
        </div>
      ) : null}

      <section>
        <h2 className="mb-3 text-[15px] font-semibold">主要指数（描述性）</h2>
        <div className="grid gap-3 sm:grid-cols-3">
          {data.indices.map((q) => (
            <article
              key={q.symbol}
              className="rounded-[18px] border border-black/5 bg-white p-4"
            >
              <div className="text-[12px] text-[var(--ink-tertiary)]">{q.symbol}</div>
              <div className="mt-1 text-[16px] font-semibold">{q.name}</div>
              <div className="mt-3 text-[28px] font-semibold tracking-tight tabular-nums">
                {fmtPrice(q.price)}
              </div>
              <div className={`mt-1 text-[14px] tabular-nums ${pctColor(q.changePercent)}`}>
                {fmtPct(q.changePercent)}
              </div>
              <p className="mt-3 text-[11px] leading-snug text-[var(--ink-tertiary)]">
                来源：{q.source}
              </p>
            </article>
          ))}
        </div>
      </section>

      <section className="grid gap-3 sm:grid-cols-2">
        <article className="rounded-[18px] border border-black/5 bg-white p-5">
          <h2 className="text-[15px] font-semibold">波动相关：VIX</h2>
          {data.vix ? (
            <>
              <div className="mt-3 text-[32px] font-semibold tabular-nums">
                {fmtPrice(data.vix.price)}
              </div>
              <div className={`text-[14px] tabular-nums ${pctColor(data.vix.changePercent)}`}>
                {fmtPct(data.vix.changePercent)}
              </div>
              <p className="mt-3 text-[12.5px] leading-relaxed text-[var(--ink-secondary)]">
                VIX 是市场波动预期的公开指数水平，属于描述性指标，不是操作指令。
              </p>
              <p className="mt-2 text-[11px] text-[var(--ink-tertiary)]">
                来源：{data.vix.source}
              </p>
            </>
          ) : (
            <p className="mt-3 text-[14px] text-[var(--ink-tertiary)]">暂不可用</p>
          )}
        </article>

        <article className="rounded-[18px] border border-black/5 bg-white p-5">
          <h2 className="text-[15px] font-semibold">市场广度代理</h2>
          {data.breadth && data.breadth.sampleSize > 0 ? (
            <>
              <div className="mt-3 flex gap-6">
                <div>
                  <div className="text-[12px] text-[var(--ink-tertiary)]">上涨</div>
                  <div className="text-[28px] font-semibold text-[var(--good)] tabular-nums">
                    {data.breadth.up}
                  </div>
                </div>
                <div>
                  <div className="text-[12px] text-[var(--ink-tertiary)]">下跌</div>
                  <div className="text-[28px] font-semibold text-[var(--danger)] tabular-nums">
                    {data.breadth.down}
                  </div>
                </div>
                <div>
                  <div className="text-[12px] text-[var(--ink-tertiary)]">样本</div>
                  <div className="text-[28px] font-semibold tabular-nums">
                    {data.breadth.sampleSize}
                  </div>
                </div>
              </div>
              <p className="mt-3 text-[12.5px] leading-relaxed text-[var(--ink-secondary)]">
                {data.breadth.note}
              </p>
              <p className="mt-2 text-[11px] text-[var(--ink-tertiary)]">
                来源：{data.breadth.source}
              </p>
            </>
          ) : (
            <p className="mt-3 text-[14px] text-[var(--ink-tertiary)]">暂不可用</p>
          )}
        </article>
      </section>
    </div>
  );
}
