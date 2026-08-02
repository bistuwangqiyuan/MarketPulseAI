import type { Metadata } from "next";
import Link from "next/link";
import { MarketPanels } from "@/components/MarketPanels";
import { getMarketSnapshot } from "@/lib/market/fetch";

export const metadata: Metadata = {
  title: "客观市场仪表盘",
  description: "延迟公开行情与描述性市场指标，不构成投资建议。",
};

export const revalidate = 1800;

export default async function DashboardPage() {
  const data = await getMarketSnapshot();

  return (
    <div className="mx-auto max-w-5xl px-5 py-12 animate-fade-up">
      <MarketPanels data={data} />
      <p className="mt-8 text-[13px] text-[var(--ink-secondary)]">
        指标定义与数据边界见{" "}
        <Link href="/methodology" className="text-[var(--accent)] hover:underline">
          方法论
        </Link>
        。本页不下发任何买卖指令。
      </p>
    </div>
  );
}
