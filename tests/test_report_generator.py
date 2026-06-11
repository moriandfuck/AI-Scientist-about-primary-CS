import pytest
from ai_scientist.services.report_generator import ReportGenerator

def test_report_generator_init():
    gen = ReportGenerator()
    assert gen is not None

def test_report_generator_has_generate():
    gen = ReportGenerator()
    assert hasattr(gen, 'generate_report')
    assert hasattr(gen, 'generate_markdown')
