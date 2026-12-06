import { useEffect, useState } from "react";
import { useAuth } from "../auth";
import type { DailyChallenge } from "../types";
import { Alert, PageHeader, PrimaryButton, Spinner } from "../ui";

export function ChallengePage() {
  const { request } = useAuth();
  const [challenge, setChallenge] = useState<DailyChallenge | null>(null);
  const [choices, setChoices] = useState<Record<string, number>>({});
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    request<DailyChallenge>("/api/daily-challenge/today")
      .then(setChallenge)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not open today's challenge"));
  }, [request]);

  async function submit() {
    if (!challenge) return;
    setBusy(true);
    setError("");
    try {
      const saved = await request<DailyChallenge>("/api/daily-challenge/submit", {
        method: "POST",
        body: JSON.stringify({
          answers: challenge.questions.map((question) => ({ id: question.id, selected_index: choices[question.id] })),
        }),
      });
      setChallenge(saved);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save the challenge");
    } finally {
      setBusy(false);
    }
  }

  if (!challenge && !error) return <Spinner label="Preparing today's challenge" />;
  const complete = Boolean(challenge?.completed);
  const ready = challenge ? challenge.questions.every((question) => choices[question.id] !== undefined) : false;

  return (
    <div>
      <PageHeader
        eyebrow={challenge?.date}
        title="Daily challenge"
        subtitle="Ten questions mixing vocabulary and grammar. You can complete it once today, and the score is kept."
      />
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {complete && challenge ? (
        <div className="mb-5 rounded-2xl bg-navy-900 px-5 py-4 text-white">
          <p className="text-sm text-slate-300">Today's result</p>
          <p className="text-2xl font-semibold">{challenge.score}/{challenge.total} · {challenge.percent}%</p>
        </div>
      ) : null}
      <div className="space-y-4">
        {challenge?.questions.map((question, index) => (
          <article key={question.id} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
            <p className="text-xs font-semibold uppercase tracking-wide text-leaf-700">{question.kind} · {index + 1}/10</p>
            <h2 className="mt-2 font-semibold text-navy-900">{question.prompt}</h2>
            <div className="mt-4 grid gap-2">
              {question.options.map((option, optionIndex) => {
                const selected = complete ? question.selected_index === optionIndex : choices[question.id] === optionIndex;
                const showCorrect = complete && question.correct_index === optionIndex;
                const showWrong = complete && selected && question.correct === false;
                const tone = showCorrect ? "border-leaf-600 bg-leaf-50" : showWrong ? "border-red-300 bg-red-50" : selected ? "border-navy-800 bg-navy-50" : "border-slate-200";
                return (
                  <button
                    key={`${question.id}-${optionIndex}`}
                    type="button"
                    disabled={complete}
                    onClick={() => setChoices((current) => ({ ...current, [question.id]: optionIndex }))}
                    className={`rounded-xl border px-4 py-3 text-left text-sm ${tone}`}
                  >
                    {option}
                  </button>
                );
              })}
            </div>
            {complete && question.explanation ? <p className="mt-3 text-sm leading-6 text-slate-600">{question.explanation}</p> : null}
          </article>
        ))}
      </div>
      {challenge && !complete ? (
        <div className="mt-4">
          <PrimaryButton disabled={!ready || busy} onClick={() => void submit()}>{busy ? "Saving..." : "Submit challenge"}</PrimaryButton>
        </div>
      ) : null}
    </div>
  );
}
