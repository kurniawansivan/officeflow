export const TOKEN_KEY = 'access_token';

export function save_token(token: string) {
  if (typeof document === 'undefined') return;
  localStorage.setItem(TOKEN_KEY, token);
  sessionStorage.setItem(TOKEN_KEY, token);
  document.cookie = `${TOKEN_KEY}=${token}; Path=/; SameSite=Lax`;
}

export function read_token(): string | null {
  if (typeof document === 'undefined') return null;
  const a = localStorage.getItem(TOKEN_KEY);
  if (a) return a;
  const b = sessionStorage.getItem(TOKEN_KEY);
  if (b) return b;
  const m = document.cookie.match(/(?:^|;\s*)access_token=([^;]+)/);
  return m ? decodeURIComponent(m[1]) : null;
}

export function clear_token() {
  if (typeof document === 'undefined') return;
  localStorage.removeItem(TOKEN_KEY);
  sessionStorage.removeItem(TOKEN_KEY);
  document.cookie = `${TOKEN_KEY}=; Max-Age=0; Path=/; SameSite=Lax`;
}
