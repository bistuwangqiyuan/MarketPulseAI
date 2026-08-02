import type { Metadata } from "next";
import { WaitlistForm } from "@/components/WaitlistForm";

export const metadata: Metadata = {
  title: "定价",
  description: "MarketPulse Atlas 定价与试用意向登记。",
};

const plans = [
  {
    name: "基础版",
    price: "¥68",
    period: "/月",
    points: ["客观仪表盘", "全部素养微课", "方法论透明", "邮件更新（规划中）"],
  },
  {
    name: "专业版",
    price: "¥168",
    period: "/月",
    points: [
      "基础版全部能力",
      "历史快照导出（规划中）",
      "更细行业 ETF 观察集（规划中）",
      "优先开通扣款通道",
    ],
  },
];

export default function PricingPage() {
  return (
    <div className="mx-auto max-w-5xl px-5 py-12 animate-fade-up">
      <p className="text-[12px] font-semibold tracking-[0.08em] text-[var(--accent)] uppercase">
        Pricing
      </p>
      <h1 className="mt-1 text-[32px] font-bold tracking-tight">定价</h1>
      <p className="mt-3 max-w-2xl text-[16px] text-[var(--ink-secondary)]">
        首版核心功能免费开放，先创造可验证价值。下列价格为 BP 基准档；当前通过「申请试用」收集意向，尚未开通自动扣款（Stripe 预留）。
      </p>

      <div className="mt-8 grid gap-4 sm:grid-cols-2">
        {plans.map((p) => (
          <article
            key={p.name}
            className="rounded-[18px] border border-black/5 bg-white p-6"
          >
            <h2 className="text-[18px] font-semibold">{p.name}</h2>
            <div className="mt-3 flex items-baseline gap-1">
              <span className="text-[36px] font-bold tracking-tight">{p.price}</span>
              <span className="text-[14px] text-[var(--ink-tertiary)]">{p.period}</span>
            </div>
            <ul className="mt-4 space-y-2 text-[14px] text-[var(--ink-secondary)]">
              {p.points.map((x) => (
                <li key={x}>· {x}</li>
              ))}
            </ul>
          </article>
        ))}
      </div>

      <section className="mt-10 max-w-md rounded-[18px] border border-black/5 bg-white p-6">
        <h2 className="text-[18px] font-semibold">申请试用 / 登记意向</h2>
        <p className="mt-2 mb-4 text-[13px] text-[var(--ink-secondary)]">
          我们只会用该邮箱沟通产品进展与开通事宜，不出售名单。
        </p>
        <WaitlistForm />
      </section>
    </div>
  );
}
