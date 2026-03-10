"""
AgentOrchestrator – Orchestrates sequential agent pipeline.
Planner → Research → Market Analyst → Validation → Product Builder → Strategy → Pitch Deck
Each agent receives structured input and returns {agent, summary, data}.
"""
import json
import uuid
from pathlib import Path
from typing import Callable, Any, AsyncGenerator

from services.bedrock_client import BedrockClient
from tools.web_search import format_search_context

PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


def _load_prompt(name: str) -> str:
    """Load prompt template from prompts/ directory."""
    path = PROMPTS_DIR / f"{name}_prompt.txt"
    if path.exists():
        return path.read_text()
    return ""


def _parse_json(response: str) -> dict:
    """Parse JSON from LLM response."""
    text = response.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    return json.loads(text)


def _structured_output(agent: str, data: dict) -> dict:
    """Wrap agent output in structured format."""
    summary = data.get("summary", str(data)[:200]) if isinstance(data.get("summary"), str) else str(data)[:200]
    return {"agent": agent, "summary": summary, "data": data}


class AgentOrchestrator:
    """Runs agents sequentially with structured I/O and optional progress callback."""

    def __init__(self, on_progress: Callable[[str, str, dict], None] | None = None):
        self.bedrock = BedrockClient()
        self.on_progress = on_progress  # (event, agent_name, payload)

    def _emit(self, event: str, agent_name: str, payload: dict | None = None):
        if self.on_progress:
            self.on_progress(event, agent_name, payload or {})

    def run_planner(self, idea: str) -> dict:
        """Planner Agent."""
        self._emit("AGENT_START", "PlannerAgent")
        prompt = _load_prompt("planner") or "Output JSON with summary, key_focus_areas, subtasks, suggested_industry, suggested_vertical."
        user = f'Analyze this startup idea and create a structured plan:\n\n"{idea}"\n\nProvide the JSON breakdown.'
        resp = self.bedrock.invoke(user, prompt, max_tokens=1024, temperature=0.3)
        data = _parse_json(resp)
        out = _structured_output("PlannerAgent", data)
        self._emit("AGENT_COMPLETE", "PlannerAgent", out)
        return out

    def run_research(self, idea: str, planner: dict) -> dict:
        """Research Agent – uses web search tool."""
        self._emit("AGENT_START", "ResearchAgent")
        industry = planner.get("data", {}).get("suggested_industry", "technology")
        focus = planner.get("data", {}).get("key_focus_areas", [])
        query = f"{idea} {industry} market size trends"
        search_context = format_search_context(query, max_results=5)
        prompt = _load_prompt("research") or "Output JSON with industry_overview, market_size, key_trends, growth_drivers, regulations."
        user = f"""Startup idea: "{idea}"
Industry: {industry}
Focus: {', '.join(focus) if isinstance(focus, list) else str(focus)}

{search_context}

Generate comprehensive market research as JSON."""
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.5)
        data = _parse_json(resp)
        out = _structured_output("ResearchAgent", data)
        self._emit("AGENT_COMPLETE", "ResearchAgent", out)
        return out

    def run_analyst(self, idea: str, planner: dict, research: dict) -> dict:
        """Market Analyst Agent."""
        self._emit("AGENT_START", "MarketAnalystAgent")
        industry = planner.get("data", {}).get("suggested_industry", "technology")
        overview = research.get("data", {}).get("industry_overview", "")[:500]
        prompt = _load_prompt("analyst") or "Output JSON with competitors, swot, competitive_landscape, differentiation_opportunities."
        user = f"""Startup: "{idea}"
Industry: {industry}
Market: {overview}...

Perform competitor analysis and SWOT as JSON."""
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.5)
        data = _parse_json(resp)
        out = _structured_output("MarketAnalystAgent", data)
        self._emit("AGENT_COMPLETE", "MarketAnalystAgent", out)
        return out

    def run_validation(self, idea: str, planner: dict, analyst: dict) -> dict:
        """Validation Agent."""
        self._emit("AGENT_START", "ValidationAgent")
        landscape = str(analyst.get("data", {}).get("competitive_landscape", ""))[:400]
        prompt = _load_prompt("validation") or "Output JSON with user_personas, demand_assessment, target_segments, validation_recommendations."
        user = f"""Startup: "{idea}"
Competitive landscape: {landscape}

Define personas and demand as JSON."""
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.5)
        data = _parse_json(resp)
        out = _structured_output("ValidationAgent", data)
        self._emit("AGENT_COMPLETE", "ValidationAgent", out)
        return out

    def run_builder(self, idea: str, planner: dict, validation: dict) -> dict:
        """Product Builder Agent."""
        self._emit("AGENT_START", "ProductBuilderAgent")
        personas = validation.get("data", {}).get("user_personas", [])[:2]
        prompt = _load_prompt("builder") or "Output JSON with mvp_features, tech_stack, development_phases, roadmap_milestones."
        user = f"""Startup: "{idea}"
Personas: {json.dumps(personas)}

Define MVP and tech roadmap as JSON."""
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.5)
        data = _parse_json(resp)
        out = _structured_output("ProductBuilderAgent", data)
        self._emit("AGENT_COMPLETE", "ProductBuilderAgent", out)
        return out

    def run_strategy(self, idea: str, planner: dict, builder: dict, analyst: dict) -> dict:
        """Strategy Agent."""
        self._emit("AGENT_START", "StrategyAgent")
        mvp = str(builder.get("data", {}).get("mvp_features", []))[:600]
        diff = str(analyst.get("data", {}).get("differentiation_opportunities", []))[:400]
        prompt = _load_prompt("strategy") or "Output JSON with go_to_market, growth_strategy, marketing_phases, key_metrics."
        user = f"""Startup: "{idea}"
MVP: {mvp}
Differentiation: {diff}

Create GTM strategy as JSON."""
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.5)
        data = _parse_json(resp)
        out = _structured_output("StrategyAgent", data)
        self._emit("AGENT_COMPLETE", "StrategyAgent", out)
        return out

    def run_pitch(self, idea: str, planner: dict, all_outputs: dict) -> dict:
        """Pitch Deck Agent."""
        self._emit("AGENT_START", "PitchDeckAgent")
        r = all_outputs.get("research", {}).get("data", {})
        a = all_outputs.get("analyst", {}).get("data", {})
        v = all_outputs.get("validation", {}).get("data", {})
        b = all_outputs.get("builder", {}).get("data", {})
        s = all_outputs.get("strategy", {}).get("data", {})
        context = f"""Startup: "{idea}"
Summary: {planner.get('data', {}).get('summary', '')}
Market: {str(r.get('market_size', ''))[:300]}
Competitors: {str(a.get('competitors', []))[:400]}
Demand: {str(v.get('demand_assessment', {}))[:300]}
MVP: {str(b.get('mvp_features', []))[:400]}
GTM: {str(s.get('go_to_market', {}))[:300]}"""
        prompt = _load_prompt("pitch") or "Output JSON with title, problem, solution, market_opportunity, business_model, ask, elevator_pitch."
        user = f"Create investor pitch from:\n\n{context}"
        resp = self.bedrock.invoke(user, prompt, max_tokens=2048, temperature=0.6)
        data = _parse_json(resp)
        out = _structured_output("PitchDeckAgent", data)
        self._emit("AGENT_COMPLETE", "PitchDeckAgent", out)
        return out

    def execute(self, idea: str) -> dict:
        """Run full pipeline. Returns final report with all agent outputs."""
        idea_id = str(uuid.uuid4())
        planner = self.run_planner(idea)
        research = self.run_research(idea, planner)
        analyst = self.run_analyst(idea, planner, research)
        validation = self.run_validation(idea, planner, analyst)
        builder = self.run_builder(idea, planner, validation)
        strategy = self.run_strategy(idea, planner, builder, analyst)
        all_outputs = {
            "planner": planner,
            "research": research,
            "analyst": analyst,
            "validation": validation,
            "builder": builder,
            "strategy": strategy,
        }
        pitch = self.run_pitch(idea, planner, all_outputs)

        return {
            "idea_id": idea_id,
            "idea": idea,
            "planner": planner.get("data", planner),
            "market_research": research.get("data", research),
            "competitor_analysis": analyst.get("data", analyst),
            "validation": validation.get("data", validation),
            "product_roadmap": builder.get("data", builder),
            "strategy": strategy.get("data", strategy),
            "pitch_deck": pitch.get("data", pitch),
        }
