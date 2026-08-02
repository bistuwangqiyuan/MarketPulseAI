import { NextResponse } from "next/server";
import { getMarketSnapshot } from "@/lib/market/fetch";

export const revalidate = 1800;

export async function GET() {
  const data = await getMarketSnapshot();
  return NextResponse.json(data, {
    headers: {
      "Cache-Control": "s-maxage=1800, stale-while-revalidate=3600",
    },
  });
}
