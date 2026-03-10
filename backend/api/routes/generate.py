"""Generate API – POST /generate for multi-agent report generation."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid

from orchestrator.agent_orchestrator import AgentOrchestrator
from database.session import async_session_maker
from database.models import Idea, Report

router = APIRouter()


class GenerateRequest(BaseModel):
    idea: str


class GenerateResponse(BaseModel):
    report_id: str
    idea_id: str
    report: dict
    status: str = "completed"


@router.post("/generate", response_model=GenerateResponse)
async def generate_report(request: GenerateRequest):
    """Run multi-agent pipeline and return structured report."""
    if not request.idea or len(request.idea.strip()) < 10:
        raise HTTPException(status_code=400, detail="Idea must be at least 10 characters")
    
    try:
        orchestrator = AgentOrchestrator()
        report_data = orchestrator.execute(request.idea.strip())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pipeline failed: {str(e)}")
    
    idea_id = report_data["idea_id"]
    report_id = str(uuid.uuid4())
    
    # Persist to database if available
    try:
        async with async_session_maker() as session:
            idea = Idea(id=idea_id, idea_text=request.idea.strip())
            session.add(idea)
            
            report = Report(
                id=report_id,
                idea_id=idea_id,
                market_research=report_data.get("market_research", {}),
                competitor_analysis=report_data.get("competitor_analysis", {}),
                validation=report_data.get("validation", {}),
                product_roadmap=report_data.get("product_roadmap", {}),
                strategy=report_data.get("strategy", {}),
                pitch_deck=report_data.get("pitch_deck", {}),
                status="completed",
            )
            session.add(report)
            await session.commit()
    except Exception:
        # Non-fatal: still return report if DB fails
        pass
    
    return GenerateResponse(
        report_id=report_id,
        idea_id=idea_id,
        report=report_data,
        status="completed",
    )


@router.get("/reports/{report_id}")
async def get_report(report_id: str):
    """Fetch stored report by ID."""
    from sqlalchemy import select
    from database.models import Report

    try:
        async with async_session_maker() as session:
            result = await session.execute(select(Report).where(Report.id == report_id))
            report = result.scalars().first()
            if not report:
                raise HTTPException(status_code=404, detail="Report not found")
            return {
                "id": report.id,
                "idea_id": report.idea_id,
                "market_research": report.market_research or {},
                "competitor_analysis": report.competitor_analysis or {},
                "validation": report.validation or {},
                "product_roadmap": report.product_roadmap or {},
                "strategy": report.strategy or {},
                "pitch_deck": report.pitch_deck or {},
                "status": report.status,
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Database error. Report may not be persisted.")
