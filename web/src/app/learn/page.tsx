import type { Metadata } from "next";
import Link from "next/link";
import { getAllLessons } from "@/lib/lessons";

export const metadata: Metadata = {
  title: "素养微课",
  description: "市场机制、术语与风险概念课程，不含投资建议。",
};

export default function LearnIndexPage() {
  const lessons = getAllLessons();

  return (
    <div className="mx-auto max-w-5xl px-5 py-12 animate-fade-up">
      <p className="text-[12px] font-semibold tracking-[0.08em] text-[var(--accent)] uppercase">
        Literacy
      </p>
      <h1 className="mt-1 text-[32px] font-bold tracking-tight">素养微课</h1>
      <p className="mt-3 max-w-2xl text-[16px] text-[var(--ink-secondary)]">
        结构化解释市场机制与信息阅读方法。课程内容可审计、可测验，不包含个股推荐或买卖指令。
      </p>
      <div className="mt-8 space-y-3">
        {lessons.map((lesson) => (
          <Link
            key={lesson.slug}
            href={`/learn/${lesson.slug}`}
            className="block rounded-[18px] border border-black/5 bg-white px-5 py-4 transition hover:border-[rgba(0,113,227,0.25)]"
          >
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <h2 className="text-[17px] font-semibold tracking-tight">
                {lesson.order}. {lesson.title}
              </h2>
              <span className="text-[12px] text-[var(--ink-tertiary)]">
                约 {lesson.minutes} 分钟
              </span>
            </div>
            <p className="mt-1 text-[14px] text-[var(--ink-secondary)]">
              {lesson.summary}
            </p>
          </Link>
        ))}
      </div>
    </div>
  );
}
