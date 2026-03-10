"""
Agent Pipeline – Orchestrates multi-agent workflow.
User Input → Planner → Research → Analyst → Validation → Builder → Strategy → Pitch → Report
"""
import uuid
from agents.planner_agent import run as planner_run
from agents.research_agent import run as research_run
from agents.analyst_agent import run as analyst_run
from agents.validation_agent import run as validation_run
from agents.builder_agent import run as builder_run
from agents.strategy_agent import run as strategy_run
from agents.pitch_agent import run as pitch_run


def execute_pipeline(idea: str) -> dict:
    """
    Execute full agent pipeline sequentially.
    Returns structured report with all agent outputs.
    """
    idea_id = str(uuid.uuid4())
    
    # 1. Planner
    planner_output = planner_run(idea)
    
    # 2. Research
    research_output = research_run(idea, planner_output)
    
    # 3. Market Analyst
    analyst_output = analyst_run(idea, planner_output, research_output)
    
    # 4. Validation
    validation_output = validation_run(idea, planner_output, analyst_output)
    
    # 5. Product Builder
    builder_output = builder_run(idea, planner_output, validation_output)
    
    # 6. Strategy
    strategy_output = strategy_run(idea, planner_output, builder_output, analyst_output)
    
    # 7. Pitch Deck
    all_outputs = {
        "planner": planner_output,
        "research": research_output,
        "analyst": analyst_output,
        "validation": validation_output,
        "builder": builder_output,
        "strategy": strategy_output,
    }
    pitch_output = pitch_run(idea, planner_output, all_outputs)
    
    # Assemble final report
    report = {
        "idea_id": idea_id,
        "idea": idea,
        "planner": planner_output,
        "market_research": research_output,
        "competitor_analysis": analyst_output,
        "validation": validation_output,
        "product_roadmap": builder_output,
        "strategy": strategy_output,
        "pitch_deck": pitch_output,
    }
    
    return report
