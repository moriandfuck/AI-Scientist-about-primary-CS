import pytest
from ai_scientist.agents.orchestrator import Orchestrator

def test_orchestrator_init():
    orchestrator = Orchestrator()
    assert orchestrator is not None

def test_orchestrator_has_run():
    orchestrator = Orchestrator()
    assert hasattr(orchestrator, 'run')
