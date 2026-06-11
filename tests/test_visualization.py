import pytest
from ai_scientist.services.visualization import Visualizer

def test_visualizer_init():
    viz = Visualizer()
    assert viz is not None

def test_visualizer_has_methods():
    viz = Visualizer()
    assert hasattr(viz, 'generate_flowchart')
    assert hasattr(viz, 'generate_architecture')
    assert hasattr(viz, 'generate_chart')
