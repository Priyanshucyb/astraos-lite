const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

export async function postJson<T>(path: string, body: unknown): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body)
  });
  if (!response.ok) throw new Error(await response.text());
  return response.json();
}

export async function uploadPdf(file: File): Promise<Record<string, unknown>> {
  const form = new FormData();
  form.append("file", file);
  const response = await fetch(`${API_BASE}/memory/upload`, { method: "POST", body: form });
  if (!response.ok) throw new Error(await response.text());
  return response.json();
}
