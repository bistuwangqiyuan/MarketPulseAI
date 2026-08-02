import { NextRequest, NextResponse } from "next/server";
import { getMarketSnapshot } from "@/lib/market/fetch";

/**
 * Warm market cache. On Vercel, protect with Authorization: Bearer $CRON_SECRET.
 * Without CRON_SECRET, allow only in development.
 */
export async function GET(req: NextRequest) {
  const secret = process.env.CRON_SECRET;
  const auth = req.headers.get("authorization");
  const vercelCron = req.headers.get("x-vercel-cron");
  const ok =
    (secret && auth === `Bearer ${secret}`) ||
    (!secret && vercelCron === "1") ||
    (!secret && process.env.NODE_ENV !== "production");

  if (!ok) {
    return NextResponse.json({ error: "unauthorized" }, { status: 401 });
  }

  const snap = await getMarketSnapshot();
  return NextResponse.json({
    ok: true,
    status: snap.status,
    asOf: snap.asOf,
    indices: snap.indices.length,
  });
}
