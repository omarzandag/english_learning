import { useEffect, useState } from "react";
import { useAuth } from "../auth";
import type { VocabularyPage, VocabularyWord, WordState } from "../types";
import { Alert, EmptyState, Field, fieldClass, LevelSelect, PageHeader, PrimaryButton, SecondaryButton, Spinner } from "../ui";
import { applyWordState, WordCard } from "./wordCards";

export function VocabularyPage() {
  const { request } = useAuth();
  const [search, setSearch] = useState("");
  const [query, setQuery] = useState("");
  const [level, setLevel] = useState("");
  const [learned, setLearned] = useState("");
  const [favoriteOnly, setFavoriteOnly] = useState(false);
  const [page, setPage] = useState(1);
  const [data, setData] = useState<VocabularyPage | null>(null);
  const [error, setError] = useState("");
  const [busyId, setBusyId] = useState<number | null>(null);

  useEffect(() => {
    const timer = window.setTimeout(() => setQuery(search.trim()), 300);
    return () => window.clearTimeout(timer);
  }, [search]);

  useEffect(() => {
    setPage(1);
  }, [query, level, learned, favoriteOnly]);

  useEffect(() => {
    const params = new URLSearchParams({ page: String(page), page_size: "12" });
    if (query) params.set("search", query);
    if (level) params.set("level", level);
    if (learned) params.set("learned", learned);
    if (favoriteOnly) params.set("favorite", "true");
    setError("");
    request<VocabularyPage>(`/api/vocabulary?${params.toString()}`)
      .then(setData)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load vocabulary"));
  }, [request, page, query, level, learned, favoriteOnly]);

  async function update(word: VocabularyWord, path: string, body?: unknown) {
    setBusyId(word.id);
    try {
      const state = await request<WordState>(path, {
        method: "POST",
        body: body === undefined ? undefined : JSON.stringify(body),
      });
      setData((current) =>
        current
          ? { ...current, items: current.items.map((item) => (item.id === word.id ? applyWordState(item, state) : item)) }
          : current,
      );
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not update this word");
    } finally {
      setBusyId(null);
    }
  }

  return (
    <div>
      <PageHeader eyebrow="Catalog" title="Vocabulary" subtitle="Search the word list, filter by level, and save the words you want to review." />
      <div className="mb-5 grid gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-card md:grid-cols-4">
        <Field label="Search">
          <input className={fieldClass} value={search} placeholder="Word, definition, or French" onChange={(event) => setSearch(event.target.value)} />
        </Field>
        <Field label="Level">
          <LevelSelect allowAll value={level} onChange={setLevel} />
        </Field>
        <Field label="Status">
          <select className={fieldClass} value={learned} onChange={(event) => setLearned(event.target.value)}>
            <option value="">All words</option>
            <option value="true">Learned</option>
            <option value="false">Not learned</option>
          </select>
        </Field>
        <label className="flex items-end gap-2 pb-2 text-sm font-medium text-slate-700">
          <input type="checkbox" checked={favoriteOnly} onChange={(event) => setFavoriteOnly(event.target.checked)} />
          Favorites only
        </label>
      </div>
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {!data ? <Spinner label="Loading words" /> : null}
      {data && data.items.length === 0 ? (
        <EmptyState title="No words match" body="Try another search, or clear the level and favorite filters." />
      ) : null}
      {data && data.items.length > 0 ? (
        <>
          <p className="mb-3 text-sm text-slate-500">{data.total} words · page {data.page} of {Math.max(data.pages, 1)}</p>
          <div className="grid gap-4 md:grid-cols-2">
            {data.items.map((word) => (
              <WordCard
                key={word.id}
                word={word}
                busy={busyId === word.id}
                onFavorite={(item) => void update(item, `/api/vocabulary/${item.id}/favorite`)}
                onLearned={(item) => void update(item, `/api/vocabulary/${item.id}/learned`, { learned: !item.is_learned })}
              />
            ))}
          </div>
          <div className="mt-5 flex gap-2">
            <SecondaryButton disabled={page <= 1} onClick={() => setPage((current) => current - 1)}>Previous</SecondaryButton>
            <PrimaryButton disabled={page >= data.pages} onClick={() => setPage((current) => current + 1)}>Next</PrimaryButton>
          </div>
        </>
      ) : null}
    </div>
  );
}
