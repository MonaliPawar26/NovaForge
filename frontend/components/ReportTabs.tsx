"use client";

import { BarChart3, Users, Package, Target, Presentation } from "lucide-react";

export type TabId = "market" | "competitors" | "roadmap" | "strategy" | "pitch";

const TABS: { id: TabId; label: string; icon: React.ElementType }[] = [
  { id: "market", label: "Market Research", icon: BarChart3 },
  { id: "competitors", label: "Competitor Analysis", icon: Users },
  { id: "roadmap", label: "Product Roadmap", icon: Package },
  { id: "strategy", label: "Strategy Plan", icon: Target },
  { id: "pitch", label: "Pitch Deck", icon: Presentation },
];

type Props = {
  activeTab: TabId;
  onTabChange: (tab: TabId) => void;
};

export function ReportTabs({ activeTab, onTabChange }: Props) {
  return (
    <div className="flex flex-wrap gap-2">
      {TABS.map(({ id, label, icon: Icon }) => (
        <button
          key={id}
          onClick={() => onTabChange(id)}
          className={`
            flex items-center gap-2 px-4 py-2.5 rounded-xl font-medium transition-all
            ${
              activeTab === id
                ? "bg-cyan-500/20 text-cyan-400 border border-cyan-500/50 shadow-lg shadow-cyan-500/10"
                : "bg-dark-800/80 text-slate-400 hover:text-white border border-dark-600 hover:border-dark-500"
            }
          `}
        >
          <Icon className="w-4 h-4" />
          {label}
        </button>
      ))}
    </div>
  );
}
