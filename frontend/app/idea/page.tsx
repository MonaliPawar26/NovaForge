"use client";

import { useState, useCallback } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { ArrowLeft } from "lucide-react";
import { IdeaInput } from "@/components/IdeaInput";
import { AgentPipeline } from "@/components/AgentPipeline";
import { connectPipelineWebSocket } from "@/lib/websocket";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function IdeaInputPage() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [activeAgent, setActiveAgent] = useState<string | null>(null);
  const [completedAgents, setCompletedAgents] = useState<Set<string>>(new Set());
  const [showPipeline, setShowPipeline] = useState(false);
  const router = useRouter();

  const handleSubmit = useCallback(
    async (idea: string) => {
      setError("");
      setLoading(true);
      setShowPipeline(true);
      setActiveAgent(null);
      setCompletedAgents(new Set());

      let completed = false;
      const ws = connectPipelineWebSocket(idea, (event) => {
        if (event.type === "AGENT_START") {
          setActiveAgent(event.agent);
        } else if (event.type === "AGENT_COMPLETE") {
          setCompletedAgents((prev) => new Set([...prev, event.agent]));
          setActiveAgent(null);
        } else if (event.type === "REPORT_COMPLETE") {
          completed = true;
          setLoading(false);
          if (typeof window !== "undefined") {
            sessionStorage.setItem(
              `novaforge_report_${event.report_id}`,
              JSON.stringify(event.report)
            );
          }
          router.push(`/results?reportId=${event.report_id}`);
        } else if (event.type === "error") {
          setError(event.detail);
          setLoading(false);
        }
      });

      ws.onclose = () => {
        if (!completed && loading) {
          setError("Connection closed. Try HTTP fallback or check backend.");
          setLoading(false);
        }
      };
    },
    [router]
  );

  return (
    <div className="min-h-screen bg-dark-900">
      <div className="container mx-auto px-6 py-12 max-w-6xl">
        <Link
          href="/"
          className="inline-flex items-center gap-2 text-slate-400 hover:text-white mb-8 transition-colors"
        >
          <ArrowLeft className="w-4 h-4" />
          Back to Home
        </Link>

        <div className="grid lg:grid-cols-2 gap-12">
          <div>
            <h1 className="text-4xl font-bold mb-2 gradient-text">
              Enter Your Startup Idea
            </h1>
            <p className="text-slate-400 mb-10">
              Describe your startup or project. Our AI agents will analyze it and
              produce a full strategic report.
            </p>
            <IdeaInput
              onSubmit={handleSubmit}
              loading={loading}
              error={error}
            />
          </div>

          <div className="glass-card rounded-2xl p-6 border border-dark-600">
            <h2 className="text-lg font-semibold mb-4 text-cyan-400">
              Agent Pipeline
            </h2>
            {showPipeline ? (
              <AgentPipeline
                activeAgent={activeAgent}
                completedAgents={completedAgents}
              />
            ) : (
              <p className="text-slate-500 text-sm">
                Submit an idea to see agents run in real time.
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
