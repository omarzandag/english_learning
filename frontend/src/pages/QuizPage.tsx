import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { useAuth } from "../auth";
import { formatWhen } from "../format";
import type { AttemptHistory, AttemptResult, CheckResult, GrammarQuestion } from "../types";
import { Alert, EmptyState, Field, fieldClass, LevelSelect, PageHeader, PrimaryButton, SecondaryButton, Spinner } from "../ui";

interface CheckedAnswer extends CheckResult {
  selected: number;
}

export function QuizPage() {
  const { request } = useAuth();
  const [params] = useSearchParams();
  const [category, setCategory] = useState(params.get("category") ?? "");
  const [level, setLevel] = useState("");
  const [questions, setQuestions] = useState<GrammarQuestion[] | null>(null);
  const [answers, setAnswers] = useState<Record<number, CheckedAnswer>>({});
  const [history, setHistory] = useState<AttemptHistory[]>([]);
  const [result, setResult] = useState<AttemptResult | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function loadHistory() {
    request<AttemptHistory[]>("/api/grammar/attempts")
      .then(setHistory)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load quiz history"));
  }

  useEffect(() => {
    loadHistory();
    // History is loaded once per signed-in session token.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [request]);

  async function startQuiz() {
    const query = new URLSearchParams({ limit: "5" });
    if (category) query.set("category", category);
    if (level) query.set("level", level);
    setBusy(true);
    setError("");
    setResult(null);
    setAnswers({});
    try {
      const rows = await request<GrammarQuestion[]>(`/api/grammar/questions?${query.toString()}`);
      setQuestions(rows);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not start the quiz");
    } finally {
      setBusy(false);
    }
  }

  async function choose(question: GrammarQuestion, selected: number) {
    if (answers[question.id] || busy) return;
    setBusy(true);
    try {
      const check = await request<CheckResult>("/api/grammar/check", {
        method: "POST",
        body: JSON.stringify({ question_id: question.id, selected_index: selected }),
      });
      setAnswers((current) => ({ ...current, [question.id]: { ...check, selected } }));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not check that answer");
    } finally {
      setBusy(false);
    }
  }

  async function finish() {
    if (!questions) return;
    setBusy(true);
    try {
      const saved = await request<AttemptResult>("/api/grammar/attempts", {
        method: "POST",
        body: JSON.stringify({
          answers: questions.map((question) => ({
            question_id: question.id,
            selected_index: answers[question.id].selected,
          })),
        }),
      });
      setResult(saved);
      setQuestions(null);
      loadHistory();
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save the quiz");
    } finally {
      setBusy(false);
    }
  }

  const answered = questions ? questions.every((question) => answers[question.id]) : false;

  return (
    <div>
      <PageHeader eyebrow="Practice" title="Grammar quiz" subtitle="Choose an answer to see the explanation immediately. The score is saved when you finish." />
      <div className="mb-5 grid gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-card md:grid-cols-[1fr_180px_auto] md:items-end">
        <Field label="Category">
          <select className={fieldClass} value={category} onChange={(event) => setCategory(event.target.value)}>
            {["", "tenses", "articles", "prepositions", "conditionals", "modal verbs", "passive voice", "reported speech"].map((item) => (
              <option key={item || "all"} value={item}>{item || "Mixed categories"}</option>
            ))}
          </select>
        </Field>
        <Field label="Level">
          <LevelSelect allowAll value={level} onChange={setLevel} />
        </Field>
        <PrimaryButton disabled={busy} onClick={() => void startQuiz()}>{busy && !questions ? "Loading..." : "Start quiz"}</PrimaryButton>
      </div>
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {result ? (
        <div className="mb-5 rounded-2xl border border-leaf-100 bg-leaf-50 p-5">
          <h2 className="text-lg font-semibold text-navy-900">Score saved: {result.score}/{result.total} ({result.percent}%)</h2>
          <p className="mt-1 text-sm text-slate-600">Category: {result.category}</p>
        </div>
      ) : null}
      {questions && questions.length === 0 ? <EmptyState title="No questions for this filter" body="Choose another category or level." /> : null}
      <div className="space-y-4">
        {questions?.map((question, index) => {
          const answer = answers[question.id];
          return (
            <article key={question.id} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
              <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{question.level} · {question.category} · Question {index + 1}</p>
              <h2 className="mt-2 font-semibold text-navy-900">{question.prompt}</h2>
              <div className="mt-4 grid gap-2">
                {question.options.map((option, optionIndex) => {
                  const selected = answer?.selected === optionIndex;
                  const correctOption = answer && answer.correct_index === optionIndex;
                  const tone = correctOption ? "border-leaf-600 bg-leaf-50" : selected ? "border-red-300 bg-red-50" : "border-slate-200 hover:border-navy-800";
                  return (
                    <button
                      key={option}
                      type="button"
                      disabled={Boolean(answer) || busy}
                      onClick={() => void choose(question, optionIndex)}
                      className={`rounded-xl border px-4 py-3 text-left text-sm ${tone}`}
                    >
                      {option}
                    </button>
                  );
                })}
              </div>
              {answer ? <p className="mt-3 text-sm leading-6 text-slate-600">{answer.explanation}</p> : null}
            </article>
          );
        })}
      </div>
      {questions && questions.length > 0 ? (
        <div className="mt-4">
          <SecondaryButton disabled={!answered || busy} onClick={() => void finish()}>Save score</SecondaryButton>
        </div>
      ) : null}
      <section className="mt-8">
        <h2 className="text-lg font-semibold text-navy-900">Quiz history</h2>
        {history.length === 0 ? <p className="mt-2 text-sm text-slate-500">Finished quizzes will be listed here.</p> : (
          <ul className="mt-3 divide-y divide-slate-200 rounded-2xl border border-slate-200 bg-white">
            {history.map((item) => (
              <li key={item.id} className="flex items-center justify-between gap-3 px-4 py-3 text-sm">
                <span className="font-medium capitalize text-navy-900">{item.category || "Mixed"}</span>
                <span className="text-slate-500">{item.score}/{item.total} · {item.percent}% · {formatWhen(item.created_at)}</span>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
