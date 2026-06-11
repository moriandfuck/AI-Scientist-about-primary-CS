from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Literature(BaseModel):
    id: Optional[str] = None
    title: str
    authors: List[str]
    abstract: str
    url: str
    source: str  # arxiv, github
    retrieved_at: datetime = datetime.now()

class Hypothesis(BaseModel):
    id: Optional[str] = None
    title: str
    problem: str
    rationale: str
    methods: List[str]
    expected_results: Optional[str] = None
    references: List[str] = []
    created_at: datetime = datetime.now()

class Experiment(BaseModel):
    id: Optional[str] = None
    hypothesis_id: str
    name: str
    description: str
    dataset: str
    baselines: List[str]
    metrics: List[str]
    implementation: Optional[str] = None

class ResearchPlan(BaseModel):
    id: Optional[str] = None
    hypothesis_id: str
    title: Optional[str] = None
    abstract: Optional[str] = None
    steps: List[str]
    metrics: List[str]
    expected_outcomes: Optional[str] = None
