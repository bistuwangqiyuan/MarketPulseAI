import { NextRequest, NextResponse } from "next/server";

type Body = {
  email?: string;
  plan?: string;
};

function isEmail(v: string): boolean {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
}

export async function POST(req: NextRequest) {
  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "无效 JSON" }, { status: 400 });
  }

  const email = (body.email ?? "").trim().toLowerCase();
  const plan = body.plan === "pro" ? "pro" : "basic";

  if (!isEmail(email)) {
    return NextResponse.json({ ok: false, error: "请输入有效邮箱" }, { status: 400 });
  }

  const payload = {
    email,
    plan,
    ts: new Date().toISOString(),
    source: "marketpulse-atlas",
  };

  const webhook = process.env.WAITLIST_WEBHOOK_URL;
  if (webhook) {
    try {
      const res = await fetch(webhook, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        console.error("waitlist webhook failed", res.status);
        return NextResponse.json(
          { ok: false, error: "登记通道暂时不可用" },
          { status: 502 },
        );
      }
    } catch (err) {
      console.error("waitlist webhook error", err);
      return NextResponse.json(
        { ok: false, error: "登记通道暂时不可用" },
        { status: 502 },
      );
    }
  } else {
    // Durable store not configured — accept and log (deploy-safe).
    console.log("WAITLIST_EVENT", JSON.stringify(payload));
  }

  return NextResponse.json({ ok: true });
}
