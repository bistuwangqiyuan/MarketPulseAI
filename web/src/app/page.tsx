import Link from "next/link";

export default function HomePage() {
  return (
    <div className="mx-auto max-w-5xl px-5">
      <section className="animate-fade-up flex min-h-[78vh] flex-col justify-center border-b border-black/5 py-16">
        <p className="mb-3 text-[12px] font-semibold tracking-[0.08em] text-[var(--accent)] uppercase">
          MarketPulse Atlas
        </p>
        <h1 className="mb-3 max-w-[12em] text-[clamp(40px,7vw,64px)] font-bold leading-[1.05] tracking-[-0.035em]">
          MarketPulse AI
        </h1>
        <p className="mb-4 max-w-[20em] text-[clamp(22px,3.2vw,30px)] font-semibold tracking-[-0.02em] text-[var(--ink)]">
          看懂市场机制，而不是追逐信号
        </p>
        <p className="mb-9 max-w-[34em] text-[18px] leading-relaxed text-[var(--ink-secondary)]">
          零人工运营的股市素养微课与客观市场仪表盘：用可追溯的公开数据描述市场状态，
          用结构化课程解释机制与风险——明确不做荐股、不做买卖信号。
        </p>
        <div className="flex flex-wrap gap-3">
          <Link
            href="/dashboard"
            className="inline-flex items-center rounded-full bg-[var(--ink)] px-5 py-2.5 text-[14px] font-medium text-white transition hover:opacity-90"
          >
            打开客观仪表盘
          </Link>
          <Link
            href="/learn"
            className="inline-flex items-center rounded-full border border-[rgba(0,113,227,0.35)] px-5 py-2.5 text-[14px] font-medium text-[var(--accent)] transition hover:bg-[var(--accent-soft)]"
          >
            开始素养学习
          </Link>
        </div>
      </section>

      <section className="grid gap-4 py-14 sm:grid-cols-3">
        {[
          {
            title: "客观描述",
            body: "指数点位、波动相关指标与简化广度代理——只陈述，不指令。",
          },
          {
            title: "素养优先",
            body: "从市场机制、术语到风险概念，用可检验的小测验巩固理解。",
          },
          {
            title: "合规边界",
            body: "每页声明非投顾；方法论公开；源失败时降级而不是编造。",
          },
        ].map((item) => (
          <div
            key={item.title}
            className="rounded-[18px] border border-black/5 bg-white p-5"
          >
            <h2 className="mb-2 text-[17px] font-semibold tracking-tight">
              {item.title}
            </h2>
            <p className="text-[14px] leading-relaxed text-[var(--ink-secondary)]">
              {item.body}
            </p>
          </div>
        ))}
      </section>
    </div>
  );
}
