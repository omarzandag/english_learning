import { speakEnglish } from "../format";
import type { VocabularyWord, WordState } from "../types";
import { LevelBadge, SecondaryButton } from "../ui";

export function WordCard({
  word,
  onFavorite,
  onLearned,
  busy,
}: {
  word: VocabularyWord;
  onFavorite: (word: VocabularyWord) => void;
  onLearned: (word: VocabularyWord) => void;
  busy: boolean;
}) {
  return (
    <article className="flex h-full flex-col rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
      <div className="flex items-start justify-between gap-3">
        <div>
          <h2 className="text-xl font-semibold capitalize text-navy-900">{word.word}</h2>
          <p className="text-sm text-slate-500">{word.pronunciation} · {word.part_of_speech}</p>
        </div>
        <LevelBadge level={word.difficulty} />
      </div>
      <p className="mt-4 text-sm leading-6 text-slate-700">{word.definition}</p>
      <p className="mt-2 text-sm font-medium text-leaf-700">{word.french_translation}</p>
      <p className="mt-3 text-sm italic leading-6 text-slate-600">“{word.example_sentence}”</p>
      <div className="mt-auto flex flex-wrap gap-2 pt-5">
        <SecondaryButton disabled={busy} onClick={() => speakEnglish(word.word)}>Listen</SecondaryButton>
        <SecondaryButton disabled={busy} onClick={() => onFavorite(word)}>{word.is_favorite ? "Unfavorite" : "Favorite"}</SecondaryButton>
        <SecondaryButton disabled={busy} onClick={() => onLearned(word)}>{word.is_learned ? "Mark unlearned" : "Mark learned"}</SecondaryButton>
      </div>
    </article>
  );
}

export function applyWordState(word: VocabularyWord, state: WordState): VocabularyWord {
  return {
    ...word,
    is_favorite: state.is_favorite,
    is_learned: state.is_learned,
    known_count: state.known_count,
    unknown_count: state.unknown_count,
  };
}
