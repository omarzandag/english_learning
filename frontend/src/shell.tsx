import { useState } from "react";
import { NavLink, Navigate, Outlet } from "react-router-dom";
import { useAuth } from "./auth";
import { FullScreenLoading } from "./ui";

const links = [
  { to: "/", label: "Dashboard", end: true },
  { to: "/vocabulary", label: "Vocabulary" },
  { to: "/daily-words", label: "Word of the day" },
  { to: "/flashcards", label: "Flashcards" },
  { to: "/grammar", label: "Grammar" },
  { to: "/quiz", label: "Quizzes" },
  { to: "/challenge", label: "Daily challenge" },
  { to: "/reading", label: "Reading" },
  { to: "/writing", label: "Writing" },
  { to: "/progress", label: "Progress" },
  { to: "/profile", label: "Profile" },
];

function SideNav({ onNavigate }: { onNavigate?: () => void }) {
  const { user, logout } = useAuth();
  return (
    <div className="flex h-full flex-col bg-navy-900 text-slate-200">
      <div className="border-b border-white/10 px-5 py-6">
        <p className="text-xs font-semibold uppercase tracking-[0.18em] text-leaf-100">Learn daily</p>
        <p className="mt-1 text-xl font-semibold text-white">EnglishBoost</p>
      </div>
      <nav className="flex-1 space-y-1 overflow-y-auto px-3 py-4">
        {links.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            end={link.end}
            onClick={onNavigate}
            className={({ isActive }) =>
              `block rounded-xl px-3 py-2.5 text-sm font-medium transition ${
                isActive ? "bg-white text-navy-900" : "text-slate-300 hover:bg-white/10 hover:text-white"
              }`
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
      <div className="border-t border-white/10 p-4">
        <p className="truncate text-sm font-semibold text-white">{user?.display_name}</p>
        <p className="truncate text-xs text-slate-400">{user?.email}</p>
        <button
          type="button"
          onClick={() => void logout()}
          className="mt-3 w-full rounded-xl border border-white/15 px-3 py-2 text-sm font-semibold text-white hover:bg-white/10"
        >
          Log out
        </button>
      </div>
    </div>
  );
}

export function ProtectedRoute() {
  const { user, ready } = useAuth();
  if (!ready) return <FullScreenLoading />;
  if (!user) return <Navigate to="/login" replace />;
  return <Outlet />;
}

export function GuestRoute() {
  const { user, ready } = useAuth();
  if (!ready) return <FullScreenLoading />;
  if (user) return <Navigate to="/" replace />;
  return <Outlet />;
}

export function AppShell() {
  const [open, setOpen] = useState(false);
  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[260px_1fr]">
      <aside className="hidden lg:block">
        <div className="sticky top-0 h-screen">
          <SideNav />
        </div>
      </aside>
      {open ? (
        <div className="fixed inset-0 z-40 lg:hidden">
          <button className="absolute inset-0 bg-navy-900/50" aria-label="Close menu" onClick={() => setOpen(false)} />
          <div className="relative h-full w-72 max-w-[80vw] shadow-card">
            <SideNav onNavigate={() => setOpen(false)} />
          </div>
        </div>
      ) : null}
      <div className="min-w-0">
        <header className="sticky top-0 z-30 flex items-center justify-between border-b border-slate-200 bg-white/90 px-4 py-3 backdrop-blur lg:hidden">
          <button type="button" className="rounded-lg border border-slate-300 px-3 py-2 text-sm font-semibold text-navy-900" onClick={() => setOpen(true)}>
            Menu
          </button>
          <p className="font-semibold text-navy-900">EnglishBoost</p>
        </header>
        <main className="mx-auto max-w-6xl px-4 py-6 sm:px-6 sm:py-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
