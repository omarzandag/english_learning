import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../auth";
import { LEVELS } from "../types";
import { Alert, Field, fieldClass, PrimaryButton } from "../ui";

function BrandPanel() {
  return (
    <div className="hidden bg-navy-900 p-10 text-white lg:flex lg:flex-col lg:justify-between">
      <div>
        <p className="text-xs font-semibold uppercase tracking-[0.18em] text-leaf-100">EnglishBoost</p>
        <h1 className="mt-4 max-w-sm text-4xl font-semibold leading-tight">A daily place to practice real English.</h1>
        <p className="mt-4 max-w-sm text-sm leading-6 text-slate-300">
          Vocabulary, grammar, reading, and writing stay attached to your account. Refresh the page and your progress is still there.
        </p>
      </div>
      <p className="text-sm text-slate-400">Levels A1 through C2 · French translations · saved scores</p>
    </div>
  );
}

export function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      await login(email, password);
      navigate("/");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Login failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="grid min-h-screen lg:grid-cols-2">
      <BrandPanel />
      <div className="flex items-center justify-center px-4 py-12">
        <form onSubmit={onSubmit} className="w-full max-w-md space-y-5">
          <div>
            <p className="text-sm font-semibold text-leaf-700 lg:hidden">EnglishBoost</p>
            <h2 className="text-3xl font-semibold text-navy-900">Welcome back</h2>
            <p className="mt-2 text-sm text-slate-500">Log in to continue today's practice.</p>
          </div>
          {error ? <Alert>{error}</Alert> : null}
          <Field label="Email">
            <input className={fieldClass} type="email" required value={email} onChange={(event) => setEmail(event.target.value)} />
          </Field>
          <Field label="Password">
            <input className={fieldClass} type="password" required value={password} onChange={(event) => setPassword(event.target.value)} />
          </Field>
          <PrimaryButton type="submit" disabled={busy}>
            {busy ? "Signing in..." : "Log in"}
          </PrimaryButton>
          <p className="text-sm text-slate-500">
            New here? <Link className="font-semibold text-navy-800" to="/register">Create an account</Link>
          </p>
        </form>
      </div>
    </div>
  );
}

export function RegisterPage() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [displayName, setDisplayName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [level, setLevel] = useState("A1");
  const [goal, setGoal] = useState(10);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      await register({
        email,
        password,
        display_name: displayName,
        english_level: level,
        daily_goal: goal,
      });
      navigate("/");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Registration failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="grid min-h-screen lg:grid-cols-2">
      <BrandPanel />
      <div className="flex items-center justify-center px-4 py-12">
        <form onSubmit={onSubmit} className="w-full max-w-md space-y-4">
          <div>
            <p className="text-sm font-semibold text-leaf-700 lg:hidden">EnglishBoost</p>
            <h2 className="text-3xl font-semibold text-navy-900">Create your account</h2>
            <p className="mt-2 text-sm text-slate-500">Use at least 8 characters, with one letter and one number.</p>
          </div>
          {error ? <Alert>{error}</Alert> : null}
          <Field label="Display name">
            <input className={fieldClass} required minLength={2} value={displayName} onChange={(event) => setDisplayName(event.target.value)} />
          </Field>
          <Field label="Email">
            <input className={fieldClass} type="email" required value={email} onChange={(event) => setEmail(event.target.value)} />
          </Field>
          <Field label="Password">
            <input className={fieldClass} type="password" required value={password} onChange={(event) => setPassword(event.target.value)} />
          </Field>
          <div className="grid gap-4 sm:grid-cols-2">
            <Field label="English level">
              <select className={fieldClass} value={level} onChange={(event) => setLevel(event.target.value)}>
                {LEVELS.map((item) => (
                  <option key={item}>{item}</option>
                ))}
              </select>
            </Field>
            <Field label="Daily goal">
              <input className={fieldClass} type="number" min={1} max={50} value={goal} onChange={(event) => setGoal(Number(event.target.value))} />
            </Field>
          </div>
          <PrimaryButton type="submit" disabled={busy}>
            {busy ? "Creating account..." : "Create account"}
          </PrimaryButton>
          <p className="text-sm text-slate-500">
            Already registered? <Link className="font-semibold text-navy-800" to="/login">Log in</Link>
          </p>
        </form>
      </div>
    </div>
  );
}
