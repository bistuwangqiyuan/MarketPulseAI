import Link from "next/link";
import { DISCLAIMER_SHORT } from "@/lib/compliance";

export function SiteFooter() {
  return (
    <footer className="mt-auto border-t border-black/5">
      <div className="mx-auto max-w-5xl px-5 py-10">
        <p className="text-[12.5px] leading-relaxed text-[var(--ink-tertiary)]">
          {DISCLAIMER_SHORT}
        </p>
        <div className="mt-4 flex flex-wrap gap-4 text-[12.5px] text-[var(--ink-secondary)]">
          <Link href="/methodology" className="hover:text-[var(--accent)]">
            方法论与数据源
          </Link>
          <Link href="/pricing" className="hover:text-[var(--accent)]">
            定价与试用
          </Link>
          <span>© MarketPulse AI · Atlas</span>
        </div>
      </div>
    </footer>
  );
}
