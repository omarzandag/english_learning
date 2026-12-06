import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { api, setUnauthorizedHandler } from "./api";
import type { TokenResponse, User } from "./types";

const TOKEN_KEY = "englishboost_token";

interface RegisterInput {
  email: string;
  password: string;
  display_name: string;
  english_level: string;
  daily_goal: number;
}

interface AuthValue {
  user: User | null;
  token: string | null;
  ready: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (input: RegisterInput) => Promise<void>;
  logout: () => Promise<void>;
  updateUser: (user: User) => void;
  request: <T>(path: string, options?: RequestInit) => Promise<T>;
}

const AuthContext = createContext<AuthValue | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [token, setToken] = useState<string | null>(() => localStorage.getItem(TOKEN_KEY));
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(false);

  const clear = useCallback(() => {
    localStorage.removeItem(TOKEN_KEY);
    setToken(null);
    setUser(null);
  }, []);

  useEffect(() => {
    setUnauthorizedHandler(clear);
  }, [clear]);

  useEffect(() => {
    const stored = localStorage.getItem(TOKEN_KEY);
    if (!stored) {
      setReady(true);
      return;
    }
    api<User>("/api/auth/me", {}, stored)
      .then((profile) => {
        setToken(stored);
        setUser(profile);
      })
      .catch(() => clear())
      .finally(() => setReady(true));
  }, [clear]);

  const saveSession = useCallback((session: TokenResponse) => {
    localStorage.setItem(TOKEN_KEY, session.access_token);
    setToken(session.access_token);
    setUser(session.user);
  }, []);

  const login = useCallback(
    async (email: string, password: string) => {
      const session = await api<TokenResponse>("/api/auth/login", {
        method: "POST",
        body: JSON.stringify({ email, password }),
      });
      saveSession(session);
    },
    [saveSession],
  );

  const register = useCallback(
    async (input: RegisterInput) => {
      const session = await api<TokenResponse>("/api/auth/register", {
        method: "POST",
        body: JSON.stringify(input),
      });
      saveSession(session);
    },
    [saveSession],
  );

  const logout = useCallback(async () => {
    if (token) {
      await api("/api/auth/logout", { method: "POST" }, token).catch(() => undefined);
    }
    clear();
  }, [token, clear]);

  const request = useCallback(
    <T,>(path: string, options: RequestInit = {}) => api<T>(path, options, token),
    [token],
  );

  const value = useMemo<AuthValue>(
    () => ({ user, token, ready, login, register, logout, updateUser: setUser, request }),
    [user, token, ready, login, register, logout, request],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const value = useContext(AuthContext);
  if (!value) throw new Error("useAuth must be used inside AuthProvider");
  return value;
}
