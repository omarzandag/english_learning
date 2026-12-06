import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useAuth } from "../auth";
import type { Lesson } from "../types";
import { Alert, EmptyState, Field, LevelSelect, fieldClass, LevelBadge, PageHeader, Spinner } from "../ui";

export function GrammarPage() {
  const { request } = useAuth();
  const [lessons, setLessons] = useState<Lesson[] | null>(null);
  const [category, setCategory] = useState("");
  const [level, setLevel] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    const params = new URLSearchParams();
    if (category) params.set("category", category);
    if (level) params.set("level", level);
    request<Lesson[]>(`/api/grammar/lessons?${params.toString()}`)
      .then(setLessons)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load lessons"));
  }, [request, category, level]);

  const categories = Array.from(new Set((lessons ?? []).map((lesson) => lesson.category))).sort();

  return (
    <div>
      <PageHeader eyebrow="Reference" title="Grammar" subtitle="Read a short explanation, then try the matching quiz." />
      <div className="mb-5 grid gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-card sm:grid-cols-2">
        <Field label="Category">
          <select className={fieldClass} value={category} onChange={(event) => setCategory(event.target.value)}>
            <option value="">All categories</option>
            {["tenses", "articles", "prepositions", "conditionals", "modal verbs", "passive voice", "reported speech"]
              .concat(categories.filter((item) => !["tenses", "articles", "prepositions", "conditionals", "modal verbs", "passive voice", "reported speech"].includes(item)))
              .map((item) => (
                <option key={item} value={item}>{item}</option>
              ))}
          </select>
        </Field>
        <Field label="Level">
          <LevelSelect allowAll value={level} onChange={setLevel} />
        </Field>
      </div>
      {error ? <Alert>{error}</Alert> : null}
      {!lessons && !error ? <Spinner label="Loading lessons" /> : null}
      {lessons && lessons.length === 0 ? <EmptyState title="No lessons for this filter" body="Choose another category or level." /> : null}
      <div className="grid gap-4 md:grid-cols-2">
        {lessons?.map((lesson) => (
          <Link key={lesson.id} to={`/grammar/${lesson.id}`} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card transition hover:-translate-y-0.5">
            <div className="flex items-center justify-between gap-3">
              <p className="text-xs font-semibold uppercase tracking-wide text-leaf-700">{lesson.category}</p>
              <LevelBadge level={lesson.level} />
            </div>
            <h2 className="mt-2 text-lg font-semibold text-navy-900">{lesson.title}</h2>
            <p className="mt-2 text-sm leading-6 text-slate-600">{lesson.summary}</p>
          </Link>
        ))}
      </div>
    </div>
  );
}

export function GrammarLessonPage() {
  const { lessonId } = useParams();
  const { request } = useAuth();
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    request<Lesson>(`/api/grammar/lessons/${lessonId}`)
      .then(setLesson)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Lesson not found"));
  }, [request, lessonId]);

  if (error) return <Alert>{error}</Alert>;
  if (!lesson) return <Spinner label="Loading lesson" />;

  return (
    <div>
      <PageHeader
        eyebrow={lesson.category}
        title={lesson.title}
        subtitle={lesson.summary}
        action={<Link className="text-sm font-semibold text-navy-800" to={`/quiz?category=${encodeURIComponent(lesson.category)}`}>Practice this category</Link>}
      />
      <article className="rounded-2xl border border-slate-200 bg-white p-6 shadow-card">
        <LevelBadge level={lesson.level} />
        <div className="mt-4 space-y-4 text-sm leading-7 text-slate-700">
          {lesson.content.split("\n\n").map((paragraph) => (
            <p key={paragraph}>{paragraph}</p>
          ))}
        </div>
        <h2 className="mt-8 text-lg font-semibold text-navy-900">Examples</h2>
        <ul className="mt-3 space-y-3">
          {lesson.examples.map((example) => (
            <li key={example.sentence} className="rounded-xl bg-leaf-50 px-4 py-3">
              <p className="font-medium text-navy-900">{example.sentence}</p>
              <p className="mt-1 text-sm text-slate-600">{example.note}</p>
            </li>
          ))}
        </ul>
      </article>
    </div>
  );
}
