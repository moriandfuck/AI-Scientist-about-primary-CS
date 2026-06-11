import pytest
from ai_scientist.agents.hypothesis_agent import HypothesisAgent

def test_hypothesis_agent_init():
    agent = HypothesisAgent(mimo_client=None)
    assert agent is not None

def test_hypothesis_agent_has_generate():
    agent = HypothesisAgent(mimo_client=None)
    assert hasattr(agent, 'generate')