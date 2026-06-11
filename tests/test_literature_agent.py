import pytest
from ai_scientist.agents.literature_agent import LiteratureAgent

def test_literature_agent_init():
    agent = LiteratureAgent()
    assert agent is not None

def test_literature_agent_has_search():
    agent = LiteratureAgent()
    assert hasattr(agent, 'search_arxiv')
    assert hasattr(agent, 'search_github')