export type Level = "A1" | "A2" | "B1" | "B2" | "C1" | "C2";

export interface User {
  id: number;
  email: string;
  display_name: string;
  english_level: Level;
  daily_goal: number;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface VocabularyWord {
  id: number;
  word: string;
  part_of_speech: string;
  definition: string;
  french_translation: string;
  example_sentence: string;
  pronunciation: string;
  difficulty: Level;
  is_learned: boolean;
  is_favorite: boolean;
  known_count: number;
  unknown_count: number;
}

export interface VocabularyPage {
  items: VocabularyWord[];
  total: number;
  page: number;
  page_size: number;
  pages: number;
}

export interface WordState {
  word_id: number;
  is_learned: boolean;
  is_favorite: boolean;
  known_count: number;
  unknown_count: number;
}

export interface Lesson {
  id: number;
  title: string;
  category: string;
  level: Level;
  sort_order: number;
  summary: string;
  content: string;
  examples: { sentence: string; note: string }[];
}

export interface GrammarQuestion {
  id: number;
  category: string;
  level: Level;
  prompt: string;
  options: string[];
}

export interface CheckResult {
  question_id: number;
  correct: boolean;
  correct_index: number;
  explanation: string;
}

export interface AttemptResult {
  id: number;
  score: number;
  total: number;
  percent: number;
  category: string;
  results: {
    question_id: number;
    prompt: string;
    selected_index: number;
    correct_index: number;
    correct: boolean;
    explanation: string;
  }[];
}

export interface AttemptHistory {
  id: number;
  quiz_type: string;
  category: string | null;
  score: number;
  total: number;
  percent: number;
  created_at: string;
}

export interface DailyQuestion {
  id: string;
  kind: string;
  category: string;
  prompt: string;
  options: string[];
  correct_index: number | null;
  explanation: string | null;
  selected_index: number | null;
  correct: boolean | null;
}

export interface DailyChallenge {
  date: string;
  completed: boolean;
  score: number | null;
  total: number;
  percent: number | null;
  questions: DailyQuestion[];
}

export interface PassageSummary {
  id: number;
  title: string;
  level: Level;
  excerpt: string;
  word_count: number;
  question_count: number;
  best_score: number | null;
  best_total: number | null;
  attempts: number;
}

export interface ReadingDetail {
  id: number;
  title: string;
  level: Level;
  content: string;
  questions: { id: number; question: string; options: string[] }[];
  best_score: number | null;
  best_total: number | null;
  attempts: number;
}

export interface ReadingResult {
  score: number;
  total: number;
  percent: number;
  results: {
    id: number;
    question: string;
    options: string[];
    selected_index: number;
    correct_index: number;
    correct: boolean;
    explanation: string;
  }[];
}

export interface WritingEntry {
  id: number;
  title: string;
  content: string;
  word_count: number;
  sentence_count: number;
  feedback: string;
  created_at: string;
}

export interface Activity {
  id: number;
  activity_type: string;
  summary: string;
  created_at: string;
}

export interface DayCount {
  date: string;
  count: number;
}

export interface QuizPoint {
  label: string;
  kind: string;
  score: number;
  taken_at: string;
}

export interface Dashboard {
  display_name: string;
  english_level: string;
  daily_goal: number;
  today_actions: number;
  learned_words: number;
  quiz_average: number | null;
  streak: number;
  recent_activity: Activity[];
  weekly_activity: DayCount[];
  quiz_trend: QuizPoint[];
}

export interface ProgressReport {
  learned_words: number;
  favorite_words: number;
  catalog_size: number;
  quiz_average: number | null;
  streak: number;
  flashcards_known: number;
  flashcards_unknown: number;
  flashcard_accuracy: number | null;
  readings_completed: number;
  writings_submitted: number;
  learned_by_level: { level: string; count: number }[];
  daily_activity: DayCount[];
  quiz_trend: QuizPoint[];
  history: {
    id: number;
    kind: string;
    label: string;
    score: number;
    total: number;
    percent: number;
    created_at: string;
  }[];
}

export const LEVELS: Level[] = ["A1", "A2", "B1", "B2", "C1", "C2"];
