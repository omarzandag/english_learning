import { useEffect, useState } from "react";
import { useAuth } from "../auth";
import type { VocabularyWord, WordState } from "../types";
import { Alert, PageHeader, Spinner } from "../ui";
import { applyWordState, WordCard } from "./wordCards";

export function DailyWordsPage() {
  const { request } = useAuth();
  const [date, setDate] = useState("");
  const [words, setWords] = useState<VocabularyWord[] | null>(null);
  const [error, setError] = useState("");
  const [busyId, setBusyId] = useState<number | null>(null);

  useEffect(() => {
    request<{ date: string; words: VocabularyWord[] }>("/api/vocabulary/daily")
      .then((payload) => {
        setDate(payload.date);
        setWords(payload.words);
      })
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load today's words"));
  }, [request]);

  async function update(word: VocabularyWord, path: string, body?: unknown) {
    setBusyId(word.id);
    try {
      const state = await request<WordState>(path, {
        method: "POST",
        body: body === undefined ? undefined : JSON.stringify(body),
      });
      setWords((current) => current?.map((item) => (item.id === word.id ? applyWordState(item, state) : item)) ?? null);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not update this word");
    } finally {
      setBusyId(null);
    }
  }

  return (
    <div>
      <PageHeader eyebrow={date || "Today"} title="Vocabulary of the day" subtitle="Five words chosen for this date. Favorites and learned marks are saved to your account." />
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {!words && !error ? <Spinner label="Choosing today's words" /> : null}
      <div className="grid gap-4 md:grid-cols-2">
        {words?.map((word) => (
          <WordCard
            key={word.id}
            word={word}
            busy={busyId === word.id}
            onFavorite={(item) => void update(item, `/api/vocabulary/${item.id}/favorite`)}
            onLearned={(item) => void update(item, `/api/vocabulary/${item.id}/learned`, { learned: !item.is_learned })}
          />
        ))}
      </div>
    </div>
  );
}
