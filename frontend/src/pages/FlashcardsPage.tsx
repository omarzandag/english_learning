import { useEffect, useState } from "react";
import { useAuth } from "../auth";
import { speakEnglish } from "../format";
import type { Level, VocabularyWord, WordState } from "../types";
import { Alert, EmptyState, Field, LevelSelect, PageHeader, PrimaryButton, SecondaryButton, Spinner } from "../ui";

export function FlashcardsPage() {
  const { request } = useAuth();
  const [level, setLevel] = useState("");
  const [unlearnedOnly, setUnlearnedOnly] = useState(true);
  const [cards, setCards] = useState<VocabularyWord[] | null>(null);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [known, setKnown] = useState(0);
  const [unknown, setUnknown] = useState(0);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function load() {
    const params = new URLSearchParams({ limit: "20" });
    if (level) params.set("level", level);
    if (unlearnedOnly) params.set("unlearned_only", "true");
    setCards(null);
    setIndex(0);
    setFlipped(false);
    setKnown(0);
    setUnknown(0);
    request<VocabularyWord[]>(`/api/flashcards?${params.toString()}`)
      .then(setCards)
      .catch((reason) => setError(reason instanceof Error ? reason.message : "Could not load flashcards"));
  }

  useEffect(() => {
    load();
    // Reload when the filters change. load closes over the latest request and filters.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [request, level, unlearnedOnly]);

  const card = cards?.[index];

  async function review(wasKnown: boolean) {
    if (!card) return;
    setBusy(true);
    try {
      await request<WordState>("/api/flashcards/review", {
        method: "POST",
        body: JSON.stringify({ word_id: card.id, known: wasKnown }),
      });
      if (wasKnown) setKnown((count) => count + 1);
      else setUnknown((count) => count + 1);
      setFlipped(false);
      setIndex((current) => Math.min(current + 1, (cards?.length ?? 1) - 1));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save this review");
    } finally {
      setBusy(false);
    }
  }

  const finished = cards !== null && cards.length > 0 && known + unknown >= cards.length;

  return (
    <div>
      <PageHeader
        eyebrow="Review"
        title="Flashcards"
        subtitle="Flip a card, then record whether you knew it. Each answer is stored with your progress."
        action={<SecondaryButton onClick={load}>New set</SecondaryButton>}
      />
      <div className="mb-5 flex flex-col gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-card sm:flex-row sm:items-end">
        <div className="sm:w-48">
          <Field label="Level">
            <LevelSelect allowAll value={level} onChange={(value) => setLevel(value as Level | "")} />
          </Field>
        </div>
        <label className="flex items-center gap-2 pb-2 text-sm font-medium text-slate-700">
          <input type="checkbox" checked={unlearnedOnly} onChange={(event) => setUnlearnedOnly(event.target.checked)} />
          Unlearned words only
        </label>
        <p className="pb-2 text-sm text-slate-500 sm:ml-auto">Knew {known} · Practice {unknown}</p>
      </div>
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {!cards ? <Spinner label="Preparing cards" /> : null}
      {cards && cards.length === 0 ? <EmptyState title="No cards in this set" body="Clear the unlearned filter or choose another level." /> : null}
      {card && !finished ? (
        <div className="mx-auto max-w-xl">
          <button type="button" className="flip-scene block w-full text-left" onClick={() => setFlipped((value) => !value)}>
            <div className={`flip-card ${flipped ? "is-flipped" : ""}`}>
              <div className="flip-face flex flex-col items-center justify-center rounded-3xl border border-slate-200 bg-white p-8 shadow-card">
                <p className="text-xs font-semibold uppercase tracking-wide text-leaf-700">{card.difficulty} · {card.part_of_speech}</p>
                <h2 className="mt-3 text-4xl font-semibold capitalize text-navy-900">{card.word}</h2>
                <p className="mt-2 text-slate-500">{card.pronunciation}</p>
                <p className="mt-6 text-sm text-slate-400">Click to flip</p>
              </div>
              <div className="flip-face flip-back flex flex-col justify-center rounded-3xl border border-slate-200 bg-navy-900 p-8 text-white shadow-card">
                <p className="text-lg leading-7">{card.definition}</p>
                <p className="mt-3 font-medium text-leaf-100">{card.french_translation}</p>
                <p className="mt-4 text-sm italic text-slate-300">{card.example_sentence}</p>
              </div>
            </div>
          </button>
          <div className="mt-4 flex flex-wrap gap-2">
            <SecondaryButton onClick={() => speakEnglish(card.word)}>Listen</SecondaryButton>
            <SecondaryButton disabled={index === 0} onClick={() => { setFlipped(false); setIndex((current) => current - 1); }}>Previous</SecondaryButton>
            <SecondaryButton disabled={index >= cards.length - 1} onClick={() => { setFlipped(false); setIndex((current) => current + 1); }}>Next</SecondaryButton>
            <PrimaryButton disabled={busy} onClick={() => void review(true)}>Know it</PrimaryButton>
            <SecondaryButton disabled={busy} onClick={() => void review(false)}>Don't know it</SecondaryButton>
          </div>
          <p className="mt-3 text-sm text-slate-500">Card {index + 1} of {cards.length}</p>
        </div>
      ) : null}
      {finished ? (
        <EmptyState title="Set complete" body={`You knew ${known} and marked ${unknown} for more practice. Start a new set whenever you are ready.`} />
      ) : null}
    </div>
  );
}
