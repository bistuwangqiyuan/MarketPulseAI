import Link from "next/link";

const links = [
  { href: "/dashboard", label: "仪表盘" },
  { href: "/learn", label: "素养课" },
  { href: "/methodology", label: "方法论" },
  { href: "/pricing", label: "定价" },
];

export function SiteHeader() {
  return (
    <header className="sticky top-0 z-40 border-b border-black/5 bg-[rgba(245,245,247,0.82)] backdrop-blur-xl">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-5 py-3.5">
        <Link href="/" className="text-[15px] font-semibold tracking-tight">
          MarketPulse <span className="text-[var(--accent)]">AI</span>
        </Link>
        <nav className="flex flex-wrap items-center justify-end gap-x-4 gap-y-1 text-[13px] text-[var(--ink-secondary)]">
          {links.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className="transition-colors hover:text-[var(--ink)]"
            >
              {l.label}
            </Link>
          ))}
        </nav>
      </div>
    </header>
  );
}
