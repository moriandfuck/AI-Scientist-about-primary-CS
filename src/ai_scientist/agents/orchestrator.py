from typing import Dict, Any, Optional
from ..models.schemas import Hypothesis, Experiment, ResearchPlan
from .literature_agent import LiteratureAgent
from .hypothesis_agent import HypothesisAgent
from .experiment_agent import ExperimentAgent
from ..services.mimo_client import MiMoClient

class Orchestrator:
    def __init__(self, mimo_api_key: Optional[str] = None, github_token: Optional[str] = None):
        self.mimo_client = MiMoClient(api_key=mimo_api_key)
        self.literature_agent = LiteratureAgent(github_token=github_token)
        self.hypothesis_agent = HypothesisAgent(mimo_client=self.mimo_client)
        self.experiment_agent = ExperimentAgent(mimo_client=self.mimo_client)

    async def run(self, query: str, domain: str = "computer science") -> Dict[str, Any]:
        print(f"[Orchestrator] Starting research for: {query}")

        print("[Orchestrator] Searching literature...")
        arxiv_results = await self.literature_agent.search_arxiv(query)
        github_results = await self.literature_agent.search_github(query)
        all_literature = arxiv_results + github_results

        print("[Orchestrator] Generating hypothesis...")
        hypothesis = await self.hypothesis_agent.generate(all_literature, domain)

        print("[Orchestrator] Designing experiment...")
        experiment = await self.experiment_agent.design(hypothesis)

        plan = ResearchPlan(
            hypothesis_id=hypothesis.id or "generated",
            title=hypothesis.title,
            abstract=f"Research on {hypothesis.problem}",
            steps=[
                f"Literature Review: Found {len(all_literature)} relevant papers",
                f"Hypothesis: {hypothesis.title}",
                f"Experiment: {experiment.name}",
                "Analysis and Validation"
            ],
            metrics=experiment.metrics
        )

        return {
            "literature": all_literature,
            "hypothesis": hypothesis,
            "experiment": experiment,
            "plan": plan
        }
