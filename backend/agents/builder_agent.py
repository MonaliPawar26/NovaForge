"""Product Builder Agent – MVP features and tech stack."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict, validation_output: dict) -> dict:
    """Execute product builder agent."""
    personas = validation_output.get("user_personas", [])
    
    system_prompt = """You are the Product Builder Agent. Define MVP features and tech stack.

Output valid JSON:
- mvp_features: Array of 5-8 features with name, description, priority (must_have/nice_to_have)
- tech_stack: Object with frontend, backend, database, infrastructure, tools
- development_phases: Array of 3-4 phases with name, duration, deliverables
- roadmap_milestones: Array of 6-10 milestones with timeline
- technical_considerations: Array of 3-5 key technical decisions

Respond ONLY with valid JSON."""

    prompt = f"""Startup idea: "{idea}"

Primary user personas: {str(personas[:2])}

Define MVP features and technology roadmap."""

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
