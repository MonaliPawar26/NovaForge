"""Strategy Agent – Go-to-market and growth strategy."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict, builder_output: dict, analyst_output: dict) -> dict:
    """Execute strategy agent."""
    system_prompt = """You are the Strategy Agent. Create go-to-market and growth strategy.

Output valid JSON:
- go_to_market: Object with launch_strategy, channel_strategy, pricing_approach, timeline
- growth_strategy: Object with acquisition_channels, retention_tactics, expansion_playbook
- marketing_phases: Array of 3-4 phases with objectives and tactics
- key_metrics: Array of 8-10 KPIs to track
- funding_recommendations: Object with suggested_stage, use_of_funds, milestones_for_next_round

Respond ONLY with valid JSON."""

    prompt = f"""Startup idea: "{idea}"

MVP features: {str(builder_output.get('mvp_features', []))[:600]}
Competitive positioning: {str(analyst_output.get('differentiation_opportunities', []))[:400]}

Create go-to-market and growth strategy."""

    response = invoke_nova(prompt, system_prompt, max_tokens=2048, temperature=0.5)
    return _parse_json(response)


def _parse_json(response: str) -> dict:
    import json
    text = response.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    return json.loads(text)
