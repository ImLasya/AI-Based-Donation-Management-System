/**
 * Production-ready API Configuration.
 * Automatically resolves the backend base URL:
 * - Uses VITE_API_BASE_URL in production / deployed environments.
 * - Automatically falls back to http://localhost:8000 for local development.
 */

export const getApiBaseUrl = (): string => {
  return import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";
};

export const getApiClientBaseUrl = (): string => {
  const rawBase = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";
  return rawBase.endsWith("/api") ? rawBase : `${rawBase}/api`;
};
