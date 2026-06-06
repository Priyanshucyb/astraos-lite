"use client";

import { useState } from "react";
import {
  Brain,
  CalendarClock,
  FileUp,
  MonitorSmartphone,
  Rocket,
  Search,
  Send,
  Sparkles
} from "lucide-react";
import { postJson, uploadPdf } from "@/components/api";

type AgentKey = "intent" | "memory" | "research" | "planner" | "android";

const quickIntents = [
  "Open Calculator on my Android phone",
  "Research open-source intent-based computing examples",
  "Plan a 24-hour hackathon execution schedule",
  "Answer from my uploaded PDF: what are the key points?"
];

const agents = [
  { key: "memory", label: "Memory", icon: Brain, hint: "PDF RAG + long-term search" },
  { key: "research", label: "Research", icon: Search, hint: "Web summary with sources" },
  { key: "planner", label: "Planner", icon: CalendarClock, hint: "Goals into workflows" },
  { key: "android", label: "Android", icon: MonitorSmartphone, hint: "DroidRun phone actions" }
] as const;

export default function Home() {
  const [intent, setIntent] = useState("Open Calculator on my Android phone");
  const [active, setActive] = useState<AgentKey>("intent");
  const [output, setOutput] = useState("AstraOS is ready. Express an intent to begin.");
  const [loading, setLoading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState("No PDF uploaded yet");

  async function run(path: string, body: unknown, nextActive: AgentKey) {
    setLoading(true);
    setActive(nextActive);
    try {
      const result = await postJson<Record<string, unknown>>(path, body);
      setOutput(JSON.stringify(result, null, 2));
    } catch (error) {
      setOutput(error instanceof Error ? error.message : "Unknown error");
    } finally {
      setLoading(false);
    }
  }

  async function onUpload(file?: File) {
    if (!file) return;
    setLoading(true);
    setActive("memory");
    try {
      const result = await uploadPdf(file);
      setUploadStatus(`${file.name} ingested`);
      setOutput(JSON.stringify(result, null, 2));
    } catch (error) {
      setOutput(error instanceof Error ? error.message : "Upload failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen">
      <section className="border-b border-black/10 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-5 py-4">
          <div>
            <p className="text-sm font-semibold uppercase tracking-wide text-signal">AstraOS Lite</p>
            <h1 className="text-2xl font-semibold text-ink">Human -&gt; Intent -&gt; Task</h1>
          </div>
          <div className="hidden items-center gap-2 text-sm font-medium text-ink sm:flex">
            <Rocket className="h-4 w-4 text-ember" />
            Stop using apps. Start expressing intent.
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-5 px-5 py-6 lg:grid-cols-[360px_1fr]">
        <aside className="space-y-4">
          <div className="rounded-lg border border-black/10 bg-white p-4">
            <div className="mb-3 flex items-center gap-2">
              <Sparkles className="h-5 w-5 text-signal" />
              <h2 className="text-lg font-semibold">Intent Console</h2>
            </div>
            <textarea
              value={intent}
              onChange={(event) => setIntent(event.target.value)}
              className="h-32 w-full resize-none rounded-md border border-black/15 p-3 text-sm outline-none focus:border-signal"
            />
            <button
              onClick={() => run("/intent", { intent }, "intent")}
              className="mt-3 flex w-full items-center justify-center gap-2 rounded-md bg-ink px-4 py-3 text-sm font-semibold text-white"
            >
              <Send className="h-4 w-4" />
              Run Intent
            </button>
          </div>

          <div className="rounded-lg border border-black/10 bg-white p-4">
            <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-black/60">Quick Demo Intents</h2>
            <div className="space-y-2">
              {quickIntents.map((item) => (
                <button
                  key={item}
                  onClick={() => setIntent(item)}
                  className="block w-full rounded-md border border-black/10 px-3 py-2 text-left text-sm hover:border-signal hover:bg-teal-50"
                >
                  {item}
                </button>
              ))}
            </div>
          </div>

          <div className="rounded-lg border border-black/10 bg-white p-4">
            <label className="flex cursor-pointer items-center justify-center gap-2 rounded-md border border-dashed border-black/30 px-3 py-4 text-sm font-medium hover:border-signal">
              <FileUp className="h-5 w-5" />
              Upload PDF Memory
              <input className="hidden" type="file" accept="application/pdf" onChange={(event) => onUpload(event.target.files?.[0])} />
            </label>
            <p className="mt-2 text-xs text-black/55">{uploadStatus}</p>
          </div>
        </aside>

        <section className="space-y-5">
          <div className="grid gap-3 md:grid-cols-4">
            {agents.map(({ key, label, icon: Icon, hint }) => (
              <button
                key={key}
                onClick={() => setActive(key)}
                className={`rounded-lg border p-4 text-left ${
                  active === key ? "border-signal bg-teal-50" : "border-black/10 bg-white"
                }`}
              >
                <Icon className="mb-3 h-6 w-6 text-ink" />
                <div className="font-semibold">{label} Agent</div>
                <div className="mt-1 text-xs text-black/55">{hint}</div>
              </button>
            ))}
          </div>

          <div className="rounded-lg border border-black/10 bg-white p-5">
            <div className="mb-4 flex flex-wrap gap-2">
              <button onClick={() => run("/memory/query", { query: intent }, "memory")} className="rounded-md bg-teal-600 px-3 py-2 text-sm font-semibold text-white">Ask Memory</button>
              <button onClick={() => run("/research", { query: intent }, "research")} className="rounded-md bg-ink px-3 py-2 text-sm font-semibold text-white">Research</button>
              <button onClick={() => run("/planner", { goal: intent }, "planner")} className="rounded-md bg-ink px-3 py-2 text-sm font-semibold text-white">Plan</button>
              <button onClick={() => run("/android", { action: intent }, "android")} className="rounded-md bg-ember px-3 py-2 text-sm font-semibold text-white">Android Action</button>
            </div>
            <div className="rounded-md bg-[#111827] p-4 text-sm text-white">
              <div className="mb-2 flex items-center justify-between border-b border-white/10 pb-2">
                <span className="font-semibold">Agent Output</span>
                <span className="text-xs text-white/60">{loading ? "Running..." : `Active: ${active}`}</span>
              </div>
              <pre className="max-h-[520px] overflow-auto whitespace-pre-wrap break-words">{output}</pre>
            </div>
          </div>
        </section>
      </section>
    </main>
  );
}
