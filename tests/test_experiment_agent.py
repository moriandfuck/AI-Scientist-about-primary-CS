import pytest
from ai_scientist.agents.experiment_agent import ExperimentAgent

def test_experiment_agent_init():
    agent = ExperimentAgent(mimo_client=None)
    assert agent is not None

def test_experiment_agent_has_design():
    agent = ExperimentAgent(mimo_client=None)
    assert hasattr(agent, 'design')