"use client";

import { useState } from "react";
import { Send, Loader2 } from "lucide-react";

type Props = {
  onSubmit: (idea: string) => Promise<void>;
  loading: boolean;
  error: string;
};

export function IdeaInput({ onSubmit, loading, error }: Props) {
  const [idea, setIdea] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!idea.trim() || idea.trim().length < 10) return;
    await onSubmit(idea.trim());
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="relative">
        <textarea
          value={idea}
          onChange={(e) => setIdea(e.target.value)}
          placeholder="e.g., An AI-powered platform that helps small businesses automate their invoicing and payments, with smart reconciliation and multi-currency support..."
          className="w-full h-48 px-6 py-4 bg-dark-800/80 border border-dark-600 rounded-2xl text-white placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-cyan-500/50 focus:border-cyan-500/50 backdrop-blur-sm resize-none transition-all"
          disabled={loading}
          maxLength={2000}
        />
        <p className="text-slate-500 text-sm mt-2">{idea.length} / 2000</p>
      </div>

      {error && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-400 text-sm">
          {error}
        </div>
      )}

      <button
        type="submit"
        disabled={loading}
        className="w-full flex items-center justify-center gap-2 px-6 py-4 bg-gradient-to-r from-cyan-500 to-violet-500 rounded-xl font-semibold text-white hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed shadow-lg shadow-cyan-500/20"
      >
        {loading ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Agents are analyzing... (1–2 min)
          </>
        ) : (
          <>
            <Send className="w-5 h-5" />
            Generate Strategic Report
          </>
        )}
      </button>
    </form>
  );
}
