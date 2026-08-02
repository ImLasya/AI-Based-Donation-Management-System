// Centralized API client. Switches between mock and real backend via env.
const rawBase = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";
const BASE_URL = rawBase.endsWith("/api") ? rawBase : `${rawBase}/api`;
export const MOCK_MODE = (import.meta.env.VITE_ENABLE_MOCK_API ?? "true") === "true";
export const APP_NAME = import.meta.env.VITE_APP_NAME ?? "Donate";

export async function apiRequest<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = typeof window !== "undefined" ? localStorage.getItem("da_token") : null;

  const { headers: callerHeaders, signal: customSignal, ...restOptions } = options;

  // Build clean typed headers object
  const requestHeaders: Record<string, string> = {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...(callerHeaders as Record<string, string> ?? {}),
  };

  // Add a 3.5-second auto-abort controller to prevent requests from hanging indefinitely
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 3500);

  try {
    const res = await fetch(`${BASE_URL}${path}`, {
      ...restOptions,
      signal: customSignal || controller.signal,
      headers: requestHeaders,
    });
    clearTimeout(timeoutId);
    if (!res.ok) throw new Error(`API ${res.status}: ${path}`);
    return res.json() as Promise<T>;
  } catch (err: any) {
    clearTimeout(timeoutId);
    if (err.name === "AbortError") {
      throw new Error(`API request timed out: ${path}`);
    }
    throw err;
  }
}

// Instant delay helper to make mock mode blazingly fast (<10ms)
export const delay = (ms: number) => new Promise((r) => setTimeout(r, Math.min(ms, 10)));
