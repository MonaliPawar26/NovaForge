"""Research Agent – Collects industry and market insights."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict) -> dict:
    """Execute research agent."""
    industry = planner_output.get("suggested_industry", "technology")
    focus_areas = planner_output.get("key_focus_areas", [])
    
    system_prompt = """You are the Research Agent. Generate industry and market insights based on the startup idea.
    
Output valid JSON:
- industry_overview: 2-3 paragraphs on the target industry
- market_size: Estimated TAM/SAM/SOM with reasoning
- key_trends: Array of 4-6 industry trends
- growth_drivers: Array of 3-5 factors driving growth
- regulations: Key regulatory considerations
- sources_and_methodology: Brief note on approach

Respond ONLY with valid JSON."""

    prompt = f"""Startup idea: "{idea}"

Industry: {industry}
Focus areas: {', '.join(focus_areas)}

Generate comprehensive market research."""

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
