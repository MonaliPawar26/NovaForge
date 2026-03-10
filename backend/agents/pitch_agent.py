"""Pitch Deck Agent – Investor-ready pitch summary."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict, all_outputs: dict) -> dict:
    """Execute pitch deck agent – consumes outputs from all prior agents."""
    system_prompt = """You are the Pitch Deck Agent. Create an investor-ready pitch summary.

Output valid JSON:
- title: Compelling one-liner for the startup
- problem: 2-3 sentences on the problem
- solution: 2-3 sentences on the solution
- market_opportunity: 2-3 sentences with key numbers
- product_overview: Brief product description
- business_model: Revenue model summary
- traction_or_milestones: Key milestones or validation
- competitive_advantage: 2-3 bullet points
- team_recommendations: Suggested team composition
- ask: Recommended funding ask and use of funds
- elevator_pitch: 60-second pitch script (3-4 sentences)

Respond ONLY with valid JSON."""

    # Build context from all prior outputs
    context = f"""Startup idea: "{idea}"
Summary: {planner_output.get('summary', '')}

Market: {all_outputs.get('research', {}).get('market_size', '')[:300]}
Competitors: {str(all_outputs.get('analyst', {}).get('competitors', []))[:400]}
Demand: {str(all_outputs.get('validation', {}).get('demand_assessment', {}))[:300]}
MVP: {str(all_outputs.get('builder', {}).get('mvp_features', []))[:400]}
GTM: {str(all_outputs.get('strategy', {}).get('go_to_market', {}))[:300]}"""

    prompt = f"""Create investor-ready pitch from this context:

{context}"""

    response = invoke_nova(prompt, system_prompt, max_tokens=2048, temperature=0.6)
    return _parse_json(response)


def _parse_json(response: str) -> dict:
    import json
    text = response.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    return json.loads(text)
