import { useEffect, useState } from "react";
import { Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useAuth } from "../auth";
import { formatDay, formatWhen } from "../format";
import type { ProgressReport } from "../types";
import { Alert, EmptyState, PageHeader, Spinner, Stat } from "../ui";

export function ProgressPage() {
  const { request } = useAuth();
  const [report, setReport] = useState<ProgressReport | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    request<ProgressReport>("/api/progress")
      .then(setReport)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load progress"));
  }, [request]);

  if (error) return <Alert>{error}</Alert>;
  if (!report) return <Spinner label="Loading progress" />;

  const activity = report.daily_activity.map((item) => ({ ...item, label: formatDay(item.date) }));
  const scores = report.quiz_trend.map((item, index) => ({
    ...item,
    label: `${index + 1}`,
    name: item.label,
  }));

  return (
    <div>
      <PageHeader eyebrow="Your record" title="Progress" subtitle="Scores, words, and daily activity come from your saved work." />
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <Stat label="Words learned" value={`${report.learned_words}/${report.catalog_size}`} hint={`${report.favorite_words} favorites`} />
        <Stat label="Quiz average" value={report.quiz_average === null ? "—" : `${report.quiz_average}%`} />
        <Stat label="Flashcard accuracy" value={report.flashcard_accuracy === null ? "—" : `${report.flashcard_accuracy}%`} hint={`${report.flashcards_known} known · ${report.flashcards_unknown} to practice`} />
        <Stat label="Streak" value={`${report.streak} day${report.streak === 1 ? "" : "s"}`} hint={`${report.readings_completed} readings · ${report.writings_submitted} writings`} />
      </div>
      <div className="mt-6 grid gap-4 lg:grid-cols-2">
        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Words learned by level</h2>
          <div className="mt-4 h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={report.learned_by_level}>
                <CartesianGrid stroke="#e2e8f0" vertical={false} />
                <XAxis dataKey="level" tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <YAxis allowDecimals={false} tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar dataKey="count" name="Words" fill="#1f8a4c" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Daily activity, 14 days</h2>
          <div className="mt-4 h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={activity}>
                <CartesianGrid stroke="#e2e8f0" vertical={false} />
                <XAxis dataKey="label" tick={{ fill: "#64748b", fontSize: 11 }} axisLine={false} tickLine={false} interval={1} />
                <YAxis allowDecimals={false} tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar dataKey="count" name="Actions" fill="#102a47" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
      </div>
      <section className="mt-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
        <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Score trend</h2>
        {scores.length === 0 ? (
          <div className="mt-4">
            <EmptyState title="No scores yet" body="Complete a grammar quiz, a reading, or the daily challenge to start this chart." />
          </div>
        ) : (
          <div className="mt-4 h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={scores}>
                <CartesianGrid stroke="#e2e8f0" vertical={false} />
                <XAxis dataKey="label" tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <YAxis domain={[0, 100]} tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip />
                <Line type="monotone" dataKey="score" name="Percent" stroke="#1f8a4c" strokeWidth={3} dot={{ r: 4 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}
      </section>
      <section className="mt-4">
        <h2 className="mb-3 text-lg font-semibold text-navy-900">Learning history</h2>
        {report.history.length === 0 ? <EmptyState title="History is empty" body="Saved quizzes, challenges, and readings will be listed here." /> : (
          <div className="overflow-x-auto rounded-2xl border border-slate-200 bg-white">
            <table className="min-w-full text-left text-sm">
              <thead className="bg-slate-50 text-xs uppercase tracking-wide text-slate-500">
                <tr>
                  <th className="px-4 py-3 font-semibold">When</th>
                  <th className="px-4 py-3 font-semibold">Type</th>
                  <th className="px-4 py-3 font-semibold">Item</th>
                  <th className="px-4 py-3 font-semibold">Score</th>
                </tr>
              </thead>
              <tbody>
                {report.history.map((item) => (
                  <tr key={`${item.kind}-${item.id}`} className="border-t border-slate-100">
                    <td className="px-4 py-3 text-slate-500">{formatWhen(item.created_at)}</td>
                    <td className="px-4 py-3 capitalize">{item.kind}</td>
                    <td className="px-4 py-3 font-medium text-navy-900">{item.label}</td>
                    <td className="px-4 py-3">{item.score}/{item.total} · {item.percent}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}
