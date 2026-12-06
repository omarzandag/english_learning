import { useEffect, useState, type FormEvent } from "react";
import { useAuth } from "../auth";
import { countWords, formatWhen } from "../format";
import type { WritingEntry } from "../types";
import { Alert, Field, fieldClass, PageHeader, PrimaryButton, Spinner } from "../ui";

const PROMPTS = [
  "Describe a place you know well and explain why it matters to you.",
  "Write about a habit you would like to change and how you could start.",
  "Tell the story of a journey, even a short one, from beginning to end.",
];

export function WritingPage() {
  const { request } = useAuth();
  const [title, setTitle] = useState("Practice paragraph");
  const [content, setContent] = useState("");
  const [prompt, setPrompt] = useState(PROMPTS[0]);
  const [history, setHistory] = useState<WritingEntry[] | null>(null);
  const [selected, setSelected] = useState<WritingEntry | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function load() {
    request<WritingEntry[]>("/api/writing")
      .then(setHistory)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load writing history"));
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [request]);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      const saved = await request<WritingEntry>("/api/writing", {
        method: "POST",
        body: JSON.stringify({ title, content }),
      });
      setSelected(saved);
      setContent("");
      load();
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save this writing");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <PageHeader
        eyebrow="Composition"
        title="Writing practice"
        subtitle="Submit a paragraph and keep the history. Feedback is a set of automatic checks for length, sentences, and repetition. It is not an AI correction."
      />
      <div className="grid gap-4 lg:grid-cols-[1.2fr_0.8fr]">
        <form onSubmit={onSubmit} className="space-y-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          {error ? <Alert>{error}</Alert> : null}
          <Field label="Prompt">
            <select className={fieldClass} value={prompt} onChange={(event) => setPrompt(event.target.value)}>
              {PROMPTS.map((item) => <option key={item}>{item}</option>)}
            </select>
          </Field>
          <p className="rounded-xl bg-navy-50 px-4 py-3 text-sm leading-6 text-navy-900">{prompt}</p>
          <Field label="Title">
            <input className={fieldClass} value={title} maxLength={120} onChange={(event) => setTitle(event.target.value)} />
          </Field>
          <Field label="Your text">
            <textarea className={`${fieldClass} min-h-56`} value={content} onChange={(event) => setContent(event.target.value)} placeholder="Write in English..." />
          </Field>
          <div className="flex items-center justify-between gap-3">
            <p className="text-sm text-slate-500">{countWords(content)} words</p>
            <PrimaryButton type="submit" disabled={busy || countWords(content) === 0}>{busy ? "Saving..." : "Save writing"}</PrimaryButton>
          </div>
        </form>
        <aside className="rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="font-semibold text-navy-900">History</h2>
          {!history ? <div className="mt-4"><Spinner label="Loading history" /></div> : null}
          {history && history.length === 0 ? <p className="mt-3 text-sm text-slate-500">Your saved paragraphs will appear here.</p> : null}
          <ul className="mt-3 space-y-2">
            {history?.map((entry) => (
              <li key={entry.id}>
                <button type="button" onClick={() => setSelected(entry)} className="w-full rounded-xl border border-slate-200 px-3 py-2 text-left hover:border-navy-800">
                  <span className="block text-sm font-semibold text-navy-900">{entry.title}</span>
                  <span className="text-xs text-slate-500">{entry.word_count} words · {formatWhen(entry.created_at)}</span>
                </button>
              </li>
            ))}
          </ul>
        </aside>
      </div>
      {selected ? (
        <article className="mt-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="text-lg font-semibold text-navy-900">{selected.title}</h2>
          <p className="mt-1 text-xs text-slate-500">{selected.word_count} words · {selected.sentence_count} sentences · {formatWhen(selected.created_at)}</p>
          <p className="mt-4 whitespace-pre-wrap text-sm leading-7 text-slate-700">{selected.content}</p>
          <h3 className="mt-5 text-sm font-semibold uppercase tracking-wide text-leaf-700">Automatic checks</h3>
          <p className="mt-2 whitespace-pre-wrap text-sm leading-6 text-slate-700">{selected.feedback}</p>
        </article>
      ) : null}
    </div>
  );
}
