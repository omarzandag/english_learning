import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useAuth } from "../auth";
import type { PassageSummary, ReadingDetail, ReadingResult } from "../types";
import { Alert, EmptyState, LevelBadge, PageHeader, PrimaryButton, Spinner } from "../ui";

export function ReadingPage() {
  const { request } = useAuth();
  const [passages, setPassages] = useState<PassageSummary[] | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    request<PassageSummary[]>("/api/reading")
      .then(setPassages)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load readings"));
  }, [request]);

  return (
    <div>
      <PageHeader eyebrow="Comprehension" title="Reading" subtitle="Read a short passage and answer the questions. Your best score is saved." />
      {error ? <Alert>{error}</Alert> : null}
      {!passages && !error ? <Spinner label="Loading passages" /> : null}
      {passages && passages.length === 0 ? <EmptyState title="No passages yet" body="Seed the database to add the reading texts." /> : null}
      <div className="grid gap-4">
        {passages?.map((passage) => (
          <Link key={passage.id} to={`/reading/${passage.id}`} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <h2 className="text-lg font-semibold text-navy-900">{passage.title}</h2>
              <LevelBadge level={passage.level} />
            </div>
            <p className="mt-3 text-sm leading-6 text-slate-600">{passage.excerpt}</p>
            <p className="mt-3 text-xs font-medium uppercase tracking-wide text-slate-500">
              {passage.word_count} words · {passage.question_count} questions
              {passage.attempts > 0 && passage.best_score !== null ? ` · best ${passage.best_score}/${passage.best_total}` : " · not attempted"}
            </p>
          </Link>
        ))}
      </div>
    </div>
  );
}

export function ReadingDetailPage() {
  const { passageId } = useParams();
  const { request } = useAuth();
  const [passage, setPassage] = useState<ReadingDetail | null>(null);
  const [choices, setChoices] = useState<Record<number, number>>({});
  const [result, setResult] = useState<ReadingResult | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    setResult(null);
    setChoices({});
    request<ReadingDetail>(`/api/reading/${passageId}`)
      .then(setPassage)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Passage not found"));
  }, [request, passageId]);

  async function submit() {
    if (!passage) return;
    setBusy(true);
    setError("");
    try {
      const saved = await request<ReadingResult>(`/api/reading/${passage.id}/submit`, {
        method: "POST",
        body: JSON.stringify({
          answers: passage.questions.map((question) => ({ id: question.id, selected_index: choices[question.id] })),
        }),
      });
      setResult(saved);
      const refreshed = await request<ReadingDetail>(`/api/reading/${passage.id}`);
      setPassage(refreshed);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not score this reading");
    } finally {
      setBusy(false);
    }
  }

  if (error && !passage) return <Alert>{error}</Alert>;
  if (!passage) return <Spinner label="Loading passage" />;
  const ready = passage.questions.every((question) => choices[question.id] !== undefined);

  return (
    <div>
      <PageHeader
        eyebrow={`Level ${passage.level}`}
        title={passage.title}
        subtitle={passage.attempts > 0 && passage.best_score !== null ? `Best score ${passage.best_score}/${passage.best_total} from ${passage.attempts} attempt(s).` : "No attempts yet."}
        action={<Link className="text-sm font-semibold text-navy-800" to="/reading">All passages</Link>}
      />
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      <article className="rounded-2xl border border-slate-200 bg-white p-6 shadow-card">
        {passage.content.split("\n\n").map((paragraph) => (
          <p key={paragraph.slice(0, 24)} className="mb-4 text-sm leading-7 text-slate-700 last:mb-0">{paragraph}</p>
        ))}
      </article>
      {result ? (
        <div className="mt-4 rounded-2xl bg-leaf-50 px-5 py-4 text-navy-900">
          <p className="text-lg font-semibold">Score: {result.score}/{result.total} ({result.percent}%)</p>
        </div>
      ) : null}
      <div className="mt-4 space-y-4">
        {passage.questions.map((question, index) => {
          const graded = result?.results.find((item) => item.id === question.id);
          return (
            <section key={question.id} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
              <h2 className="font-semibold text-navy-900">{index + 1}. {question.question}</h2>
              <div className="mt-3 grid gap-2">
                {question.options.map((option, optionIndex) => {
                  const selected = graded ? graded.selected_index === optionIndex : choices[question.id] === optionIndex;
                  const correct = graded?.correct_index === optionIndex;
                  const tone = graded && correct ? "border-leaf-600 bg-leaf-50" : graded && selected && !graded.correct ? "border-red-300 bg-red-50" : selected ? "border-navy-800 bg-navy-50" : "border-slate-200";
                  return (
                    <button
                      key={option}
                      type="button"
                      disabled={Boolean(result)}
                      onClick={() => setChoices((current) => ({ ...current, [question.id]: optionIndex }))}
                      className={`rounded-xl border px-4 py-3 text-left text-sm ${tone}`}
                    >
                      {option}
                    </button>
                  );
                })}
              </div>
              {graded ? <p className="mt-3 text-sm text-slate-600">{graded.explanation}</p> : null}
            </section>
          );
        })}
      </div>
      {!result ? (
        <div className="mt-4">
          <PrimaryButton disabled={!ready || busy} onClick={() => void submit()}>{busy ? "Scoring..." : "Submit answers"}</PrimaryButton>
        </div>
      ) : (
        <div className="mt-4">
          <PrimaryButton onClick={() => { setResult(null); setChoices({}); }}>Try again</PrimaryButton>
        </div>
      )}
    </div>
  );
}
