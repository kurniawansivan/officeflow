import { read_token } from '$lib/auth';

export async function api<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = read_token();
  const headers = new Headers(options.headers || {});
  headers.set('content-type', 'application/json');

  // do not attach Authorization when logging in
  if (token && path !== '/auth/login') {
    headers.set('authorization', `Bearer ${token}`);
  }

  const res = await fetch(`http://localhost:8000${path}`, { ...options, headers, mode: 'cors' });

  if (!res.ok) {
    let message = res.statusText || 'request failed';
    try {
      const body = await res.json();
      message = body.detail || body.message || JSON.stringify(body);
    } catch {
      try { message = await res.text(); } catch { /* ignore */ }
    }
    throw new Error(message);
  }
  return res.json() as Promise<T>;
}
