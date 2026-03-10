"""Market Analyst Agent – Competitor analysis and SWOT."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict, research_output: dict) -> dict:
    """Execute market analyst agent."""
    industry = planner_output.get("suggested_industry", "technology")
    
    system_prompt = """You are the Market Analyst Agent. Perform competitor analysis and SWOT.

Output valid JSON:
- competitors: Array of 4-6 objects with name, description, strengths, weaknesses, market_share
- swot: Object with strengths, weaknesses, opportunities, threats (each array of 3-4 items)
- competitive_landscape: 2 paragraphs overview
- differentiation_opportunities: Array of 3-5 ways to differentiate
- barriers_to_entry: Key barriers in this market

Respond ONLY with valid JSON."""

    prompt = f"""Startup idea: "{idea}"

Industry: {industry}
Market context: {research_output.get('industry_overview', '')[:500]}...

Perform competitor analysis and SWOT."""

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
