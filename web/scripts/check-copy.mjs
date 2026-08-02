import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "..");
const FORBIDDEN = [
  "买入信号",
  "卖出信号",
  "买卖信号",
  "荐股",
  "稳赚",
  "必涨",
  "目标价",
  "强烈推荐买入",
  "强烈推荐卖出",
  "buy signal",
  "sell signal",
  "strong buy",
  "guaranteed return",
];

const SKIP_FILES = new Set([
  path.join(ROOT, "src", "lib", "compliance.ts"),
  path.join(ROOT, "scripts", "check-copy.mjs"),
]);

const NEGATION =
  /(不[做会]|并非|绝[不禁止]|禁止|严禁|避免|不含|无).{0,12}$/;

const TARGETS = ["src", "content", "data"].map((p) => path.join(ROOT, p));

function walk(dir, acc = []) {
  if (!fs.existsSync(dir)) return acc;
  for (const name of fs.readdirSync(dir)) {
    const full = path.join(dir, name);
    const st = fs.statSync(full);
    if (st.isDirectory()) walk(full, acc);
    else if (/\.(tsx?|jsx?|json|md|css)$/.test(name)) acc.push(full);
  }
  return acc;
}

function isNegated(text, index) {
  const start = Math.max(0, index - 16);
  const prefix = text.slice(start, index);
  return NEGATION.test(prefix);
}

const files = TARGETS.flatMap((d) => walk(d));
let hits = 0;
for (const file of files) {
  if (SKIP_FILES.has(file)) continue;
  const text = fs.readFileSync(file, "utf8");
  const lower = text.toLowerCase();
  for (const phrase of FORBIDDEN) {
    const needle = phrase.toLowerCase();
    let from = 0;
    while (true) {
      const idx = lower.indexOf(needle, from);
      if (idx === -1) break;
      if (!isNegated(text, idx)) {
        hits += 1;
        console.error(
          `FORBIDDEN "${phrase}" in ${path.relative(ROOT, file)} @${idx}`,
        );
      }
      from = idx + needle.length;
    }
  }
}

if (hits > 0) {
  console.error(`check-copy failed: ${hits} hit(s)`);
  process.exit(1);
}
console.log(`check-copy ok (${files.length} files)`);
