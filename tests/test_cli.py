import pytest
from ai_scientist.cli.main import cli

def test_cli_exists():
    assert cli is not None
