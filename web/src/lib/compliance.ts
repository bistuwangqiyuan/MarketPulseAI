/** Forbidden copy patterns for investment-advice risk (Chinese + English). */
export const FORBIDDEN_PATTERNS: RegExp[] = [
  /买入信号/,
  /卖出信号/,
  /买卖信号/,
  /荐股/,
  /稳赚/,
  /必涨/,
  /目标价/,
  /强烈推荐买入/,
  /强烈推荐卖出/,
  /\bbuy\s*signal\b/i,
  /\bsell\s*signal\b/i,
  /\bstrong\s*buy\b/i,
  /\bguaranteed\s*return\b/i,
];

export const DISCLAIMER_SHORT =
  "本站提供教育内容与客观市场描述性数据，不构成投资建议，不做个股推荐或买卖信号。投资有风险，决策请咨询具备资质的专业人士。";

export const DISCLAIMER_LONG = `
MarketPulse Atlas（MarketPulse AI）仅提供市场机制教育、术语解释，以及基于公开来源的客观、描述性市场指标展示。
我们不提供个性化投资建议，不推荐买卖任何证券，不承诺收益。
平台内容可能存在延迟、误差或不可用；数据失败时我们会明确降级提示，绝不编造行情。
最终投资决策权始终在您本人；涉及法律/投顾事宜请咨询具备资质的人类专业者。
`.trim();

export function findForbiddenHits(text: string): string[] {
  const hits: string[] = [];
  for (const re of FORBIDDEN_PATTERNS) {
    const m = text.match(re);
    if (m) hits.push(m[0]);
  }
  return hits;
}
