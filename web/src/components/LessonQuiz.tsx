"use client";

import { useState } from "react";
import type { QuizItem } from "@/lib/lessons";

export function LessonQuiz({ quiz }: { quiz: QuizItem[] }) {
  const [selected, setSelected] = useState<Record<number, number>>({});
  const [submitted, setSubmitted] = useState(false);

  if (!quiz.length) return null;

  const correctCount = quiz.reduce((acc, item, i) => {
    return acc + (selected[i] === item.answerIndex ? 1 : 0);
  }, 0);

  return (
    <section className="mt-10 rounded-[18px] border border-black/5 bg-white p-5">
      <h2 className="text-[18px] font-semibold tracking-tight">小测验</h2>
      <p className="mt-1 text-[13px] text-[var(--ink-secondary)]">
        用于检验理解，不是交易能力测试。
      </p>
      <div className="mt-5 space-y-6">
        {quiz.map((item, qi) => (
          <div key={qi}>
            <p className="text-[14px] font-medium">
              {qi + 1}. {item.question}
            </p>
            <div className="mt-2 space-y-2">
              {item.options.map((opt, oi) => {
                const active = selected[qi] === oi;
                const show = submitted;
                const isAnswer = oi === item.answerIndex;
                let cls =
                  "w-full rounded-xl border px-3 py-2 text-left text-[13px] transition ";
                if (show && isAnswer) cls += "border-green-300 bg-green-50";
                else if (show && active && !isAnswer)
                  cls += "border-red-300 bg-red-50";
                else if (active) cls += "border-[var(--accent)] bg-[var(--accent-soft)]";
                else cls += "border-black/10 hover:border-black/20";
                return (
                  <button
                    key={oi}
                    type="button"
                    className={cls}
                    onClick={() =>
                      setSelected((s) => ({
                        ...s,
                        [qi]: oi,
                      }))
                    }
                    disabled={submitted}
                  >
                    {opt}
                  </button>
                );
              })}
            </div>
            {submitted ? (
              <p className="mt-2 text-[12.5px] text-[var(--ink-secondary)]">
                {item.explain}
              </p>
            ) : null}
          </div>
        ))}
      </div>
      {!submitted ? (
        <button
          type="button"
          className="mt-6 rounded-full bg-[var(--ink)] px-4 py-2 text-[13px] font-medium text-white disabled:opacity-40"
          disabled={Object.keys(selected).length < quiz.length}
          onClick={() => setSubmitted(true)}
        >
          提交答案
        </button>
      ) : (
        <p className="mt-6 text-[14px] font-medium">
          得分：{correctCount} / {quiz.length}
        </p>
      )}
    </section>
  );
}
