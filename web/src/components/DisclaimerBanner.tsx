import Link from "next/link";
import { DISCLAIMER_SHORT } from "@/lib/compliance";

export function DisclaimerBanner() {
  return (
    <div className="border-b border-[rgba(0,113,227,0.15)] bg-[var(--accent-soft)]">
      <div className="mx-auto flex max-w-5xl flex-col gap-1 px-5 py-2.5 text-[12px] leading-snug text-[var(--ink-secondary)] sm:flex-row sm:items-center sm:justify-between">
        <p>
          <strong className="font-semibold text-[var(--ink)]">非投顾声明：</strong>
          {DISCLAIMER_SHORT}
        </p>
        <Link
          href="/methodology"
          className="shrink-0 font-medium text-[var(--accent)] hover:underline"
        >
          了解边界 →
        </Link>
      </div>
    </div>
  );
}
