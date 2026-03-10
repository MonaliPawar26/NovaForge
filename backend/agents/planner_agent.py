"""Planner Agent – Breaks user idea into subtasks for the pipeline."""
from services.bedrock_client import invoke_nova

SYSTEM_PROMPT = """You are the Planner Agent in NovaForge AI. Your role is to analyze a startup or project idea and break it down into clear, actionable subtasks that will guide subsequent agents.

Output a structured JSON object with:
- summary: One-sentence summary of the idea
- key_focus_areas: Array of 3-5 key areas to research (e.g., market size, competitors, technology)
- subtasks: Array of 5-7 specific subtasks with "name" and "description" for each
- suggested_industry: Primary industry category
- suggested_vertical: Specific vertical or niche

Respond ONLY with valid JSON, no markdown or extra text."""


def run(idea: str) -> dict:
    """Execute planner agent."""
    prompt = f"""Analyze this startup/project idea and create a structured plan:

"{idea}"

Provide the JSON breakdown as specified."""
    
    response = invoke_nova(prompt, SYSTEM_PROMPT, max_tokens=1024, temperature=0.3)
    return _parse_response(response)


def _parse_response(response: str) -> dict:
    """Parse JSON from response, handling markdown code blocks."""
    text = response.strip()
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    
    import json
    return json.loads(text)
