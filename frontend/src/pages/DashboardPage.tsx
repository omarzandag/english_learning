import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useAuth } from "../auth";
import { formatDay, formatWhen } from "../format";
import type { Dashboard } from "../types";
import { Alert, EmptyState, PageHeader, Spinner, Stat } from "../ui";

export function DashboardPage() {
  const { request, user } = useAuth();
  const [data, setData] = useState<Dashboard | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    request<Dashboard>("/api/dashboard")
      .then(setData)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load the dashboard"));
  }, [request]);

  if (error) return <Alert>{error}</Alert>;
  if (!data) return <Spinner label="Loading your dashboard" />;

  const goalMet = data.today_actions >= data.daily_goal;
  const chartData = data.weekly_activity.map((item) => ({ ...item, label: formatDay(item.date) }));

  return (
    <div>
      <PageHeader
        eyebrow={`Level ${data.english_level}`}
        title={`Hello, ${data.display_name}`}
        subtitle={
          goalMet
            ? `You have reached today's goal of ${data.daily_goal} learning actions.`
            : `${data.today_actions} of ${data.daily_goal} learning actions completed today.`
        }
      />
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <Stat label="Words learned" value={String(data.learned_words)} hint="Marked in your vocabulary list" />
        <Stat label="Quiz average" value={data.quiz_average === null ? "—" : `${data.quiz_average}%`} hint="Grammar quizzes and daily challenges" />
        <Stat label="Streak" value={`${data.streak} day${data.streak === 1 ? "" : "s"}`} hint="Consecutive days with activity" />
        <Stat label="Today" value={`${data.today_actions}/${data.daily_goal}`} hint={user ? "Change the goal in Profile" : ""} />
      </div>

      <div className="mt-6 grid gap-4 lg:grid-cols-[1.4fr_1fr]">
        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Last 7 days</h2>
          <div className="mt-4 h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <CartesianGrid stroke="#e2e8f0" vertical={false} />
                <XAxis dataKey="label" tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <YAxis allowDecimals={false} tick={{ fill: "#64748b", fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar dataKey="count" name="Actions" fill="#102a47" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">Continue</h2>
          <div className="mt-4 grid gap-3">
            <Link className="rounded-xl bg-leaf-50 px-4 py-3 text-sm font-semibold text-leaf-700" to="/daily-words">Review five words for today</Link>
            <Link className="rounded-xl bg-navy-50 px-4 py-3 text-sm font-semibold text-navy-800" to="/challenge">Take the daily challenge</Link>
            <Link className="rounded-xl bg-slate-50 px-4 py-3 text-sm font-semibold text-navy-800" to="/quiz">Practice a grammar quiz</Link>
          </div>
          <h2 className="mt-6 text-sm font-semibold uppercase tracking-wide text-slate-500">Recent activity</h2>
          {data.recent_activity.length === 0 ? (
            <p className="mt-3 text-sm text-slate-500">Your activity will appear here after you learn a word, finish a quiz, or submit writing.</p>
          ) : (
            <ul className="mt-3 space-y-3">
              {data.recent_activity.map((item) => (
                <li key={item.id} className="border-b border-slate-100 pb-3 last:border-0">
                  <p className="text-sm font-medium text-navy-900">{item.summary}</p>
                  <p className="text-xs text-slate-500">{formatWhen(item.created_at)}</p>
                </li>
              ))}
            </ul>
          )}
        </section>
      </div>
      {data.quiz_trend.length === 0 ? (
        <div className="mt-4">
          <EmptyState title="No quiz scores yet" body="Finish a grammar quiz or the daily challenge and the score trend will show on the Progress page." />
        </div>
      ) : null}
    </div>
  );
}
