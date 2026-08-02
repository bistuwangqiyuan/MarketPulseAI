"use client";

import { useState } from "react";

export function WaitlistForm() {
  const [email, setEmail] = useState("");
  const [plan, setPlan] = useState<"basic" | "pro">("basic");
  const [status, setStatus] = useState<"idle" | "loading" | "ok" | "error">(
    "idle",
  );
  const [message, setMessage] = useState("");

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setStatus("loading");
    setMessage("");
    try {
      const res = await fetch("/api/waitlist", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, plan }),
      });
      const data = (await res.json()) as { ok?: boolean; error?: string };
      if (!res.ok || !data.ok) {
        setStatus("error");
        setMessage(data.error ?? "提交失败，请稍后重试");
        return;
      }
      setStatus("ok");
      setMessage("已收到申请。我们会在开通扣款前通过邮件联系你（当前为免费可用阶段）。");
      setEmail("");
    } catch {
      setStatus("error");
      setMessage("网络异常，请稍后重试");
    }
  }

  return (
    <form onSubmit={onSubmit} className="space-y-3">
      <label className="block text-[13px] text-[var(--ink-secondary)]">
        邮箱
        <input
          type="email"
          required
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          className="mt-1 w-full rounded-xl border border-black/10 bg-white px-3 py-2.5 text-[14px] outline-none focus:border-[var(--accent)]"
          placeholder="you@example.com"
        />
      </label>
      <label className="block text-[13px] text-[var(--ink-secondary)]">
        意向套餐
        <select
          value={plan}
          onChange={(e) => setPlan(e.target.value as "basic" | "pro")}
          className="mt-1 w-full rounded-xl border border-black/10 bg-white px-3 py-2.5 text-[14px] outline-none focus:border-[var(--accent)]"
        >
          <option value="basic">基础版 · ¥68/月</option>
          <option value="pro">专业版 · ¥168/月</option>
        </select>
      </label>
      <button
        type="submit"
        disabled={status === "loading"}
        className="rounded-full bg-[var(--ink)] px-5 py-2.5 text-[14px] font-medium text-white disabled:opacity-50"
      >
        {status === "loading" ? "提交中…" : "申请试用 / 登记意向"}
      </button>
      {message ? (
        <p
          className={`text-[13px] ${
            status === "error" ? "text-[var(--danger)]" : "text-[var(--good)]"
          }`}
        >
          {message}
        </p>
      ) : null}
    </form>
  );
}
