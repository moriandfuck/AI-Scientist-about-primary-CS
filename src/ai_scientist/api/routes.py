from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from ..agents.orchestrator import Orchestrator
from ..services.visualization import Visualizer
from ..services.report_generator import ReportGenerator

router = APIRouter()

class ResearchRequest(BaseModel):
    query: str
    domain: str = "computer science"
    github_token: Optional[str] = None

class ResearchResponse(BaseModel):
    hypothesis: dict
    experiment: dict
    plan: dict
    report: str
    flowchart: str

@router.post("/research", response_model=ResearchResponse)
async def conduct_research(request: ResearchRequest):
    try:
        orchestrator = Orchestrator(github_token=request.github_token)
        result = await orchestrator.run(request.query, request.domain)
        
        viz = Visualizer()
        flowchart = viz.generate_flowchart(result["plan"].steps)
        
        reporter = ReportGenerator()
        report = reporter.generate_report(
            result["hypothesis"],
            result["experiment"],
            result["plan"],
            result["literature"]
        )
        
        return ResearchResponse(
            hypothesis=result["hypothesis"].model_dump(),
            experiment=result["experiment"].model_dump(),
            plan=result["plan"].model_dump(),
            report=report,
            flowchart=flowchart
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))