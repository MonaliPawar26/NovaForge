"use client";

import { motion, AnimatePresence } from "framer-motion";
import { Check, Loader2 } from "lucide-react";

export type AgentState = "idle" | "running" | "completed";

export type AgentCard = {
  id: string;
  name: string;
  description: string;
  state: AgentState;
};

const AGENTS: Omit<AgentCard, "state">[] = [
  { id: "planner", name: "Planner Agent", description: "Breaking idea into subtasks" },
  { id: "research", name: "Research Agent", description: "Market insights & web search" },
  { id: "analyst", name: "Market Analyst", description: "Competitor analysis & SWOT" },
  { id: "validation", name: "Validation Agent", description: "Demand & user personas" },
  { id: "builder", name: "Product Builder", description: "MVP features & tech stack" },
  { id: "strategy", name: "Strategy Agent", description: "Go-to-market strategy" },
  { id: "pitch", name: "Pitch Deck Agent", description: "Investor pitch summary" },
];

const AGENT_MAP: Record<string, number> = {
  PlannerAgent: 0,
  ResearchAgent: 1,
  MarketAnalystAgent: 2,
  ValidationAgent: 3,
  ProductBuilderAgent: 4,
  StrategyAgent: 5,
  PitchDeckAgent: 6,
};

type Props = {
  activeAgent: string | null;
  completedAgents: Set<string>;
};

export function AgentPipeline({ activeAgent, completedAgents }: Props) {
  const cards: AgentCard[] = AGENTS.map((a, i) => {
    const agentKey = Object.keys(AGENT_MAP).find((k) => AGENT_MAP[k] === i);
    const isCompleted = agentKey ? completedAgents.has(agentKey) : false;
    const isRunning = agentKey && activeAgent === agentKey;
    return {
      ...a,
      state: (isCompleted ? "completed" : isRunning ? "running" : "idle") as AgentState,
    };
  });

  return (
    <div className="space-y-3">
      <AnimatePresence mode="popLayout">
        {cards.map((card, i) => (
          <motion.div
            key={card.id}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: i * 0.05 }}
            className={`
              flex items-center gap-4 p-4 rounded-xl border backdrop-blur-sm
              transition-all duration-300
              ${
                card.state === "completed"
                  ? "border-emerald-500/50 bg-emerald-500/5"
                  : card.state === "running"
                  ? "border-cyan-500 bg-cyan-500/10 shadow-[0_0_20px_rgba(34,211,238,0.2)]"
                  : "border-dark-600 bg-dark-800/80"
              }
            `}
          >
            <motion.div
              animate={
                card.state === "running"
                  ? { scale: [1, 1.05, 1], opacity: [0.8, 1, 0.8] }
                  : {}
              }
              transition={{ duration: 1.5, repeat: card.state === "running" ? Infinity : 0 }}
              className={`
                w-12 h-12 rounded-full flex items-center justify-center shrink-0
                ${
                  card.state === "completed"
                    ? "bg-emerald-500/20"
                    : card.state === "running"
                    ? "bg-cyan-500/20"
                    : "bg-dark-600"
                }
              `}
            >
              {card.state === "completed" ? (
                <Check className="w-6 h-6 text-emerald-400" />
              ) : card.state === "running" ? (
                <Loader2 className="w-6 h-6 text-cyan-400 animate-spin" />
              ) : (
                <span className="text-slate-500 font-medium">{i + 1}</span>
              )}
            </motion.div>
            <div className="flex-1">
              <div className="font-semibold">{card.name}</div>
              <div className="text-sm text-slate-400">{card.description}</div>
            </div>
            {card.state === "running" && (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="h-1 flex-1 max-w-[120px] rounded-full bg-dark-600 overflow-hidden"
              >
                <motion.div
                  className="h-full bg-cyan-500 rounded-full"
                  animate={{ width: ["0%", "100%", "0%"] }}
                  transition={{ duration: 2, repeat: Infinity }}
                />
              </motion.div>
            )}
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  );
}
