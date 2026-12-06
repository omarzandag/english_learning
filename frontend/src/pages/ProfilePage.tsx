import { useState, type FormEvent } from "react";
import { useAuth } from "../auth";
import type { User } from "../types";
import { Alert, Field, fieldClass, LevelSelect, levelOf, PageHeader, PrimaryButton } from "../ui";

export function ProfilePage() {
  const { user, request, updateUser } = useAuth();
  const [name, setName] = useState(user?.display_name ?? "");
  const [level, setLevel] = useState(user?.english_level ?? "A1");
  const [goal, setGoal] = useState(user?.daily_goal ?? 10);
  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function saveProfile(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    setMessage("");
    try {
      const updated = await request<User>("/api/auth/me", {
        method: "PATCH",
        body: JSON.stringify({ display_name: name, english_level: level, daily_goal: goal }),
      });
      updateUser(updated);
      setMessage("Profile saved.");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save the profile");
    } finally {
      setBusy(false);
    }
  }

  async function savePassword(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    setMessage("");
    try {
      await request<{ message: string }>("/api/auth/change-password", {
        method: "POST",
        body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
      });
      setCurrentPassword("");
      setNewPassword("");
      setMessage("Password updated.");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not change the password");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div>
      <PageHeader eyebrow="Account" title="Profile and settings" subtitle={user ? `Signed in as ${user.email}` : ""} />
      {error ? <div className="mb-4"><Alert>{error}</Alert></div> : null}
      {message ? <div className="mb-4 rounded-xl border border-leaf-100 bg-leaf-50 px-4 py-3 text-sm text-leaf-700">{message}</div> : null}
      <div className="grid gap-4 lg:grid-cols-2">
        <form onSubmit={saveProfile} className="space-y-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="font-semibold text-navy-900">Learning profile</h2>
          <Field label="Display name">
            <input className={fieldClass} required minLength={2} value={name} onChange={(event) => setName(event.target.value)} />
          </Field>
          <Field label="English level">
            <LevelSelect value={level} onChange={(value) => setLevel(levelOf(value))} />
          </Field>
          <Field label="Daily learning goal">
            <input className={fieldClass} type="number" min={1} max={50} value={goal} onChange={(event) => setGoal(Number(event.target.value))} />
          </Field>
          <PrimaryButton type="submit" disabled={busy}>Save profile</PrimaryButton>
        </form>
        <form onSubmit={savePassword} className="space-y-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-card">
          <h2 className="font-semibold text-navy-900">Change password</h2>
          <Field label="Current password">
            <input className={fieldClass} type="password" required value={currentPassword} onChange={(event) => setCurrentPassword(event.target.value)} />
          </Field>
          <Field label="New password">
            <input className={fieldClass} type="password" required value={newPassword} onChange={(event) => setNewPassword(event.target.value)} />
          </Field>
          <p className="text-sm text-slate-500">Use at least 8 characters, including a letter and a number.</p>
          <PrimaryButton type="submit" disabled={busy}>Update password</PrimaryButton>
        </form>
      </div>
    </div>
  );
}
