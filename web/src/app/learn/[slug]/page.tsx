import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { LessonQuiz } from "@/components/LessonQuiz";
import { getAllLessons, getLesson } from "@/lib/lessons";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return getAllLessons().map((l) => ({ slug: l.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const lesson = getLesson(slug);
  if (!lesson) return { title: "课程未找到" };
  return { title: lesson.title, description: lesson.summary };
}

export default async function LessonPage({ params }: Props) {
  const { slug } = await params;
  const lesson = getLesson(slug);
  if (!lesson) notFound();

  return (
    <div className="mx-auto max-w-3xl px-5 py-12 animate-fade-up">
      <Link
        href="/learn"
        className="text-[13px] text-[var(--accent)] hover:underline"
      >
        ← 返回课程列表
      </Link>
      <h1 className="mt-4 text-[32px] font-bold tracking-tight">{lesson.title}</h1>
      <p className="mt-2 text-[15px] text-[var(--ink-secondary)]">{lesson.summary}</p>
      <div className="mt-8 space-y-8">
        {lesson.sections.map((s) => (
          <section key={s.heading}>
            <h2 className="text-[18px] font-semibold tracking-tight">{s.heading}</h2>
            <p className="mt-2 text-[15px] leading-relaxed text-[var(--ink-secondary)]">
              {s.body}
            </p>
          </section>
        ))}
      </div>
      <LessonQuiz quiz={lesson.quiz} />
    </div>
  );
}
