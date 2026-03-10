"""Validation Agent – Demand prediction and user persona."""
from services.bedrock_client import invoke_nova


def run(idea: str, planner_output: dict, analyst_output: dict) -> dict:
    """Execute validation agent."""
    system_prompt = """You are the Validation Agent. Predict demand and define user personas.

Output valid JSON:
- user_personas: Array of 2-4 personas, each with name, description, pain_points, goals, demographics
- demand_assessment: Object with score_1_to_10, reasoning, key_assumptions
- target_segments: Array of 2-4 market segments with size and attractiveness
- validation_recommendations: Array of 3-5 ways to validate the idea
- risk_factors: Array of 3-5 demand/validation risks

Respond ONLY with valid JSON."""

    prompt = f"""Startup idea: "{idea}"

Competitive landscape: {str(analyst_output.get('competitive_landscape', ''))[:400]}...

Define user personas and assess demand."""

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
