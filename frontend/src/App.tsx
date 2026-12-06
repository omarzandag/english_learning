import { Navigate, Route, Routes } from "react-router-dom";
import { AppShell, GuestRoute, ProtectedRoute } from "./shell";
import { LoginPage, RegisterPage } from "./pages/AuthPages";
import { DashboardPage } from "./pages/DashboardPage";
import { VocabularyPage } from "./pages/VocabularyPage";
import { DailyWordsPage } from "./pages/DailyWordsPage";
import { FlashcardsPage } from "./pages/FlashcardsPage";
import { GrammarLessonPage, GrammarPage } from "./pages/GrammarPages";
import { QuizPage } from "./pages/QuizPage";
import { ChallengePage } from "./pages/ChallengePage";
import { ReadingDetailPage, ReadingPage } from "./pages/ReadingPages";
import { WritingPage } from "./pages/WritingPage";
import { ProgressPage } from "./pages/ProgressPage";
import { ProfilePage } from "./pages/ProfilePage";

export function App() {
  return (
    <Routes>
      <Route element={<GuestRoute />}>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
      </Route>
      <Route element={<ProtectedRoute />}>
        <Route element={<AppShell />}>
          <Route index element={<DashboardPage />} />
          <Route path="vocabulary" element={<VocabularyPage />} />
          <Route path="daily-words" element={<DailyWordsPage />} />
          <Route path="flashcards" element={<FlashcardsPage />} />
          <Route path="grammar" element={<GrammarPage />} />
          <Route path="grammar/:lessonId" element={<GrammarLessonPage />} />
          <Route path="quiz" element={<QuizPage />} />
          <Route path="challenge" element={<ChallengePage />} />
          <Route path="reading" element={<ReadingPage />} />
          <Route path="reading/:passageId" element={<ReadingDetailPage />} />
          <Route path="writing" element={<WritingPage />} />
          <Route path="progress" element={<ProgressPage />} />
          <Route path="profile" element={<ProfilePage />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
