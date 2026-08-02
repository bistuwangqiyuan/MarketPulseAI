import fs from "node:fs";
import path from "node:path";

export type QuizItem = {
  question: string;
  options: string[];
  answerIndex: number;
  explain: string;
};

export type Lesson = {
  slug: string;
  title: string;
  summary: string;
  minutes: number;
  order: number;
  sections: Array<{ heading: string; body: string }>;
  quiz: QuizItem[];
};

const DIR = path.join(process.cwd(), "content", "lessons");

export function getAllLessons(): Lesson[] {
  if (!fs.existsSync(DIR)) return [];
  const files = fs.readdirSync(DIR).filter((f) => f.endsWith(".json"));
  const lessons = files.map((f) => {
    const raw = fs.readFileSync(path.join(DIR, f), "utf8");
    return JSON.parse(raw) as Lesson;
  });
  return lessons.sort((a, b) => a.order - b.order);
}

export function getLesson(slug: string): Lesson | null {
  const file = path.join(DIR, `${slug}.json`);
  if (!fs.existsSync(file)) return null;
  return JSON.parse(fs.readFileSync(file, "utf8")) as Lesson;
}
