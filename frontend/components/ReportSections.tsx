"use client";

import type { TabId } from "./ReportTabs";

type Report = {
  market_research?: Record<string, unknown>;
  competitor_analysis?: Record<string, unknown>;
  product_roadmap?: Record<string, unknown>;
  strategy?: Record<string, unknown>;
  pitch_deck?: Record<string, unknown>;
};

type Props = { report: Report; activeTab: TabId };

export function ReportSections({ report, activeTab }: Props) {
  switch (activeTab) {
    case "market":
      return <MarketSection data={report.market_research} />;
    case "competitors":
      return <CompetitorSection data={report.competitor_analysis} />;
    case "roadmap":
      return <RoadmapSection data={report.product_roadmap} />;
    case "strategy":
      return <StrategySection data={report.strategy} />;
    case "pitch":
      return <PitchSection data={report.pitch_deck} />;
    default:
      return null;
  }
}

function MarketSection({ data }: { data?: Record<string, unknown> }) {
  if (!data) return <p className="text-slate-500">No market research data.</p>;
  const overview = data.industry_overview as string;
  const marketSize = data.market_size as string;
  const trends = (data.key_trends as string[]) || [];
  const drivers = (data.growth_drivers as string[]) || [];
  return (
    <div className="space-y-6">
      {overview && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Industry Overview</h3>
          <p className="text-slate-300 leading-relaxed">{overview}</p>
        </section>
      )}
      {marketSize && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Market Size</h3>
          <p className="text-slate-300 leading-relaxed">{marketSize}</p>
        </section>
      )}
      {trends.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Key Trends</h3>
          <ul className="list-disc list-inside text-slate-300 space-y-1">
            {trends.map((t, i) => (
              <li key={i}>{t}</li>
            ))}
          </ul>
        </section>
      )}
      {drivers.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Growth Drivers</h3>
          <ul className="list-disc list-inside text-slate-300 space-y-1">
            {drivers.map((d, i) => (
              <li key={i}>{d}</li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}

function CompetitorSection({ data }: { data?: Record<string, unknown> }) {
  if (!data) return <p className="text-slate-500">No competitor data.</p>;
  const competitors = (data.competitors as Record<string, unknown>[]) || [];
  const swot = data.swot as Record<string, string[]>;
  const landscape = data.competitive_landscape as string;
  return (
    <div className="space-y-6">
      {landscape && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Competitive Landscape</h3>
          <p className="text-slate-300 leading-relaxed">{landscape}</p>
        </section>
      )}
      {competitors.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Competitors</h3>
          <div className="space-y-4">
            {competitors.map((c, i) => (
              <div key={i} className="p-4 rounded-xl glass border border-dark-600">
                <div className="font-semibold">{c.name as string}</div>
                <p className="text-slate-400 text-sm mt-1">{c.description as string}</p>
                {c.strengths && (
                  <p className="text-sm mt-2"><span className="text-emerald-400">Strengths:</span> {String(c.strengths)}</p>
                )}
              </div>
            ))}
          </div>
        </section>
      )}
      {swot && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">SWOT</h3>
          <div className="grid grid-cols-2 gap-4">
            {["strengths", "weaknesses", "opportunities", "threats"].map((k) => (
              <div key={k} className="p-3 rounded-xl glass">
                <div className="text-sm font-medium capitalize text-slate-400">{k}</div>
                <ul className="mt-1 text-sm text-slate-300 list-disc list-inside">
                  {(swot[k] || []).map((s: string, i: number) => (
                    <li key={i}>{s}</li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}

function RoadmapSection({ data }: { data?: Record<string, unknown> }) {
  if (!data) return <p className="text-slate-500">No roadmap data.</p>;
  const features = (data.mvp_features as Record<string, unknown>[]) || [];
  const techStack = data.tech_stack as Record<string, unknown>;
  const phases = (data.development_phases as Record<string, unknown>[]) || [];
  const milestones = (data.roadmap_milestones as Record<string, unknown>[]) || [];
  return (
    <div className="space-y-6">
      {features.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">MVP Features</h3>
          <div className="space-y-2">
            {features.map((f, i) => (
              <div key={i} className="flex gap-2 items-start p-3 rounded-xl glass">
                <span className={`text-xs px-2 py-0.5 rounded ${(f.priority as string) === "must_have" ? "bg-emerald-500/20 text-emerald-400" : "bg-slate-500/20"}`}>
                  {String(f.priority || "")}
                </span>
                <span className="font-medium">{f.name as string}</span>
                <span className="text-slate-400 text-sm">– {f.description as string}</span>
              </div>
            ))}
          </div>
        </section>
      )}
      {techStack && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Tech Stack</h3>
          <div className="flex flex-wrap gap-2">
            {Object.entries(techStack).map(([k, v]) => (
              <div key={k} className="px-3 py-1 rounded-lg glass text-sm">
                <span className="text-slate-500">{k}:</span> <span className="text-slate-300">{String(v)}</span>
              </div>
            ))}
          </div>
        </section>
      )}
      {phases.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Development Phases</h3>
          <div className="space-y-2">
            {phases.map((p, i) => (
              <div key={i} className="p-3 rounded-xl glass">
                <span className="font-medium">{p.name as string}</span>
                <span className="text-slate-500 text-sm ml-2">({p.duration as string})</span>
                <p className="text-slate-400 text-sm mt-1">{p.deliverables as string}</p>
              </div>
            ))}
          </div>
        </section>
      )}
      {milestones.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Milestones</h3>
          <ul className="space-y-1">
            {milestones.map((m, i) => (
              <li key={i} className="text-slate-300">
                <span className="text-cyan-400">{m.timeline as string}</span> – {m.name || JSON.stringify(m)}
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}

function StrategySection({ data }: { data?: Record<string, unknown> }) {
  if (!data) return <p className="text-slate-500">No strategy data.</p>;
  const gtm = data.go_to_market as Record<string, unknown>;
  const growth = data.growth_strategy as Record<string, unknown>;
  const metrics = (data.key_metrics as string[]) || [];
  return (
    <div className="space-y-6">
      {gtm && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Go-to-Market</h3>
          <div className="space-y-2 text-slate-300">
            {Object.entries(gtm).map(([k, v]) => (
              <p key={k}><span className="text-slate-500 capitalize">{k.replace(/_/g, " ")}:</span> {String(v)}</p>
            ))}
          </div>
        </section>
      )}
      {growth && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Growth Strategy</h3>
          <div className="space-y-2 text-slate-300">
            {Object.entries(growth).map(([k, v]) => (
              <p key={k}><span className="text-slate-500 capitalize">{k.replace(/_/g, " ")}:</span> {String(v)}</p>
            ))}
          </div>
        </section>
      )}
      {metrics.length > 0 && (
        <section>
          <h3 className="text-lg font-semibold text-cyan-400 mb-2">Key Metrics</h3>
          <ul className="list-disc list-inside text-slate-300">
            {metrics.map((m, i) => (
              <li key={i}>{m}</li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}

function PitchSection({ data }: { data?: Record<string, unknown> }) {
  if (!data) return <p className="text-slate-500">No pitch data.</p>;
  const pitch = data as Record<string, unknown>;
  return (
    <div className="space-y-6">
      <section>
        <h3 className="text-2xl font-bold text-cyan-400 mb-4">{pitch.title as string}</h3>
        <div className="space-y-4 text-slate-300">
          <div><h4 className="text-sm font-semibold text-slate-400 mb-1">Problem</h4><p>{pitch.problem as string}</p></div>
          <div><h4 className="text-sm font-semibold text-slate-400 mb-1">Solution</h4><p>{pitch.solution as string}</p></div>
          <div><h4 className="text-sm font-semibold text-slate-400 mb-1">Market Opportunity</h4><p>{pitch.market_opportunity as string}</p></div>
          <div><h4 className="text-sm font-semibold text-slate-400 mb-1">Business Model</h4><p>{pitch.business_model as string}</p></div>
          <div><h4 className="text-sm font-semibold text-slate-400 mb-1">The Ask</h4><p>{pitch.ask as string}</p></div>
        </div>
      </section>
      {pitch.elevator_pitch && (
        <section>
          <h4 className="text-sm font-semibold text-slate-400 mb-2">Elevator Pitch</h4>
          <p className="text-slate-300 italic">&ldquo;{pitch.elevator_pitch as string}&rdquo;</p>
        </section>
      )}
    </div>
  );
}
