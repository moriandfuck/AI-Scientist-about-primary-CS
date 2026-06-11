from ai_scientist.models.schemas import Hypothesis, ResearchPlan, Experiment

def test_hypothesis_creation():
    h = Hypothesis(
        title="Test Hypothesis",
        problem="Test problem",
        rationale="Test rationale",
        methods=["method1", "method2"]
    )
    assert h.title == "Test Hypothesis"
    assert len(h.methods) == 2

def test_research_plan_creation():
    p = ResearchPlan(
        hypothesis_id="123",
        steps=["step1", "step2"],
        metrics=["accuracy", "f1"]
    )
    assert p.hypothesis_id == "123"
    assert len(p.metrics) == 2
