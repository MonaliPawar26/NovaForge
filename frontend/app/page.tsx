"use client";

import Link from "next/link";
import { Sparkles, Zap, BarChart3, Target, Rocket } from "lucide-react";

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-dark-900">
      {/* Hero Section */}
      <header className="relative overflow-hidden border-b border-dark-600">
        <div className="absolute inset-0 bg-gradient-to-br from-cyan-500/10 via-transparent to-violet-500/10" />
        <div className="container mx-auto px-6 py-24 relative">
          <div className="max-w-4xl mx-auto text-center">
            <h1 className="text-5xl md:text-7xl font-bold mb-6">
              <span className="gradient-text">NovaForge AI</span>
            </h1>
            <p className="text-xl md:text-2xl text-slate-400 mb-4">
              Agentic Startup Intelligence Platform
            </p>
            <p className="text-lg text-slate-500 mb-12 max-w-2xl mx-auto">
              Enter your startup idea. Seven autonomous AI agents collaborate to produce a complete strategic report—market research, competitor analysis, product roadmap, validation, and investor pitch.
            </p>
            <Link
              href="/idea"
              className="inline-flex items-center gap-2 px-8 py-4 bg-gradient-to-r from-cyan-500 to-violet-500 rounded-lg font-semibold text-white hover:opacity-90 transition-opacity glow-cyan"
            >
              <Sparkles className="w-5 h-5" />
              Start Your Analysis
            </Link>
          </div>
        </div>
      </header>

      {/* Features */}
      <section className="container mx-auto px-6 py-24">
        <h2 className="text-3xl font-bold text-center mb-16">How It Works</h2>
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {[
            {
              icon: Zap,
              title: "Planner Agent",
              desc: "Breaks your idea into actionable subtasks and focus areas",
            },
            {
              icon: BarChart3,
              title: "Research & Analyst",
              desc: "Market insights, competitor SWOT, and industry trends",
            },
            {
              icon: Target,
              title: "Validation & Builder",
              desc: "User personas, demand assessment, MVP features, tech stack",
            },
            {
              icon: Rocket,
              title: "Strategy & Pitch",
              desc: "Go-to-market plan and investor-ready pitch summary",
            },
          ].map(({ icon: Icon, title, desc }) => (
            <div
              key={title}
              className="p-6 rounded-xl glass-card border border-dark-600 card-hover"
            >
              <Icon className="w-12 h-12 text-accent-cyan mb-4" />
              <h3 className="text-lg font-semibold mb-2">{title}</h3>
              <p className="text-slate-400 text-sm">{desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="container mx-auto px-6 py-16 text-center">
        <div className="max-w-2xl mx-auto p-8 rounded-2xl glass-card border border-dark-600">
          <h3 className="text-2xl font-bold mb-4">Powered by Amazon Nova</h3>
          <p className="text-slate-400 mb-6">
            Built on Amazon Bedrock with Nova Pro for intelligent, structured analysis.
          </p>
          <Link
            href="/idea"
            className="inline-flex items-center gap-2 px-6 py-3 bg-dark-600 hover:bg-dark-500 rounded-lg font-medium transition-colors"
          >
            Get Started →
          </Link>
        </div>
      </section>

      <footer className="border-t border-dark-600 py-8 text-center text-slate-500 text-sm">
        NovaForge AI – Agentic Startup Intelligence
      </footer>
    </div>
  );
}
