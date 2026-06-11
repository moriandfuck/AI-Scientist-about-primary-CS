import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from ai_scientist.agents.orchestrator import Orchestrator
from ai_scientist.services.visualization import Visualizer
from ai_scientist.services.report_generator import ReportGenerator
from ai_scientist.models.schemas import Literature, Hypothesis, Experiment, ResearchPlan
from datetime import datetime


@pytest.mark.asyncio
async def test_full_workflow():
    """Integration test for the complete research workflow."""
    
    # Create mock literature results
    mock_literature = [
        Literature(
            title="Attention Is All You Need",
            authors=["Ashish Vaswani", "Noam Shazeer"],
            abstract="We propose a new simple network architecture, the Transformer...",
            url="https://arxiv.org/abs/1706.03762",
            source="arxiv"
        ),
        Literature(
            title="BERT: Pre-training of Deep Bidirectional Transformers",
            authors=["Jacob Devlin", "Ming-Wei Chang"],
            abstract="We introduce BERT, which is designed to pre-train...",
            url="https://arxiv.org/abs/1810.04805",
            source="arxiv"
        )
    ]
    
    # Create mock hypothesis
    mock_hypothesis = Hypothesis(
        id="hypo-123",
        title="Transformer Attention Optimization for Long Sequences",
        problem="Current transformer models struggle with long sequence dependencies",
        rationale="Based on analysis of attention mechanisms in recent literature",
        methods=["mathematical analysis", "empirical validation", "ablation studies"],
        expected_results="Improved performance on long sequence tasks"
    )
    
    # Create mock experiment
    mock_experiment = Experiment(
        id="exp-456",
        hypothesis_id="hypo-123",
        name="Long Sequence Transformer Benchmark",
        description="Benchmarking optimized attention mechanisms on long sequence tasks",
        dataset="Long Range Arena",
        baselines=["standard transformer", "linear attention"],
        metrics=["accuracy", "memory usage", "inference time"],
        implementation="def optimized_attention(Q, K, V): ..."
    )
    
    # Mock the orchestrator and its dependencies
    with patch('ai_scientist.agents.orchestrator.LiteratureAgent') as mock_literature_agent, \
         patch('ai_scientist.agents.orchestrator.HypothesisAgent') as mock_hypothesis_agent, \
         patch('ai_scientist.agents.orchestrator.ExperimentAgent') as mock_experiment_agent, \
         patch('ai_scientist.agents.orchestrator.MiMoClient') as mock_mimo_client:
        
        # Setup mocks
        mock_literature_instance = AsyncMock()
        mock_literature_instance.search_arxiv = AsyncMock(return_value=mock_literature)
        mock_literature_instance.search_github = AsyncMock(return_value=[])
        mock_literature_agent.return_value = mock_literature_instance
        
        mock_hypothesis_instance = AsyncMock()
        mock_hypothesis_instance.generate = AsyncMock(return_value=mock_hypothesis)
        mock_hypothesis_agent.return_value = mock_hypothesis_instance
        
        mock_experiment_instance = AsyncMock()
        mock_experiment_instance.design = AsyncMock(return_value=mock_experiment)
        mock_experiment_agent.return_value = mock_experiment_instance
        
        # Create orchestrator with mocked dependencies
        orchestrator = Orchestrator(mimo_api_key="test-key", github_token="test-token")
        viz = Visualizer()
        reporter = ReportGenerator()
        
        # Run the workflow
        result = await orchestrator.run("transformer attention mechanism")
        
        # Verify result structure
        assert "hypothesis" in result
        assert "experiment" in result
        assert "plan" in result
        assert "literature" in result
        
        # Verify the components
        assert result["hypothesis"] == mock_hypothesis
        assert result["experiment"] == mock_experiment
        assert result["literature"] == mock_literature
        
        # Verify plan structure
        plan = result["plan"]
        assert isinstance(plan, ResearchPlan)
        assert plan.hypothesis_id == mock_hypothesis.id
        assert plan.title == mock_hypothesis.title
        assert len(plan.steps) == 4
        assert "Literature Review: Found 2 relevant papers" in plan.steps[0]
        assert "Analysis and Validation" in plan.steps[3]
        
        # Test visualization
        flowchart = viz.generate_flowchart(result["plan"].steps)
        assert "graph TD" in flowchart
        
        # Test report generation
        report = reporter.generate_report(
            result["hypothesis"],
            result["experiment"],
            result["plan"],
            result["literature"]
        )
        assert result["hypothesis"].title in report


@pytest.mark.asyncio
async def test_workflow_with_mocked_services():
    """Test workflow with mocked external services."""
    
    # Mock literature search results
    mock_arxiv_results = [
        Literature(
            title="Deep Learning for NLP",
            authors=["Author One"],
            abstract="A survey of deep learning methods...",
            url="https://arxiv.org/abs/2301.00001",
            source="arxiv"
        )
    ]
    
    mock_github_results = [
        Literature(
            title="transformer-library",
            authors=["github-user"],
            abstract="A transformer implementation",
            url="https://github.com/user/transformer-library",
            source="github"
        )
    ]
    
    # Create mock hypothesis and experiment for the mocked agents
    mock_hypothesis = Hypothesis(
        title="Novel Attention Mechanism",
        problem="Existing attention mechanisms have high computational complexity",
        rationale="Based on analysis of current limitations",
        methods=["mathematical analysis", "empirical validation"],
        expected_results="Reduced complexity with maintained performance"
    )
    
    mock_experiment = Experiment(
        hypothesis_id="generated",
        name="Attention Complexity Benchmark",
        description="Benchmarking attention complexity reduction",
        dataset="GLUE Benchmark",
        baselines=["Standard Attention", "Linear Attention"],
        metrics=["Complexity", "Accuracy", "Speed"]
    )
    
    # Patch the external services
    with patch('ai_scientist.agents.orchestrator.LiteratureAgent') as mock_lit_agent, \
         patch('ai_scientist.agents.orchestrator.HypothesisAgent') as mock_hyp_agent, \
         patch('ai_scientist.agents.orchestrator.ExperimentAgent') as mock_exp_agent, \
         patch('ai_scientist.agents.orchestrator.MiMoClient') as mock_mimo:
        
        # Setup literature agent mock
        mock_lit_instance = AsyncMock()
        mock_lit_instance.search_arxiv = AsyncMock(return_value=mock_arxiv_results)
        mock_lit_instance.search_github = AsyncMock(return_value=mock_github_results)
        mock_lit_agent.return_value = mock_lit_instance
        
        # Setup MiMo client mock
        mock_mimo_instance = AsyncMock()
        mock_mimo.return_value = mock_mimo_instance
        
        # Setup hypothesis agent with mocked MiMo client
        mock_hyp_instance = AsyncMock()
        mock_hyp_instance.generate = AsyncMock(return_value=mock_hypothesis)
        mock_hyp_agent.return_value = mock_hyp_instance
        
        # Setup experiment agent with mocked MiMo client
        mock_exp_instance = AsyncMock()
        mock_exp_instance.design = AsyncMock(return_value=mock_experiment)
        mock_exp_agent.return_value = mock_exp_instance
        
        # Create orchestrator
        orchestrator = Orchestrator(mimo_api_key="test-key")
        
        # Run workflow
        result = await orchestrator.run("attention mechanism optimization")
        
        # Verify results
        assert "hypothesis" in result
        assert "experiment" in result
        assert "plan" in result
        assert "literature" in result
        
        # Verify literature search was called
        mock_lit_instance.search_arxiv.assert_called_once()
        mock_lit_instance.search_github.assert_called_once()
        
        # Verify the returned objects
        assert result["hypothesis"] == mock_hypothesis
        assert result["experiment"] == mock_experiment


def test_visualization_flowchart():
    """Test that visualization generates proper flowchart."""
    viz = Visualizer()
    
    steps = [
        "Literature Review",
        "Hypothesis Generation",
        "Experiment Design",
        "Analysis"
    ]
    
    flowchart = viz.generate_flowchart(steps)
    
    # Verify Mermaid format
    assert flowchart.startswith("graph TD")
    assert "A[Literature Review]" in flowchart
    assert "B[Hypothesis Generation]" in flowchart
    assert "C[Experiment Design]" in flowchart
    assert "D[Analysis]" in flowchart
    assert "A --> B" in flowchart
    assert "B --> C" in flowchart
    assert "C --> D" in flowchart


def test_report_generation():
    """Test report generation with mock data."""
    reporter = ReportGenerator()
    
    # Create mock data
    hypothesis = Hypothesis(
        title="Test Hypothesis",
        problem="Test problem statement",
        rationale="Test rationale",
        methods=["method1", "method2"],
        references=["http://example.com"]
    )
    
    experiment = Experiment(
        hypothesis_id="hypo-123",
        name="Test Experiment",
        description="Test experiment description",
        dataset="Test Dataset",
        baselines=["baseline1", "baseline2"],
        metrics=["accuracy", "f1-score"]
    )
    
    plan = ResearchPlan(
        hypothesis_id="hypo-123",
        title="Test Hypothesis",
        steps=["Step 1", "Step 2", "Step 3"],
        metrics=["accuracy"]
    )
    
    literature = [
        Literature(
            title="Test Paper",
            authors=["Author"],
            abstract="Test abstract",
            url="http://example.com",
            source="arxiv"
        )
    ]
    
    # Generate report
    report = reporter.generate_report(hypothesis, experiment, plan, literature)
    
    # Verify report content
    assert "Test Hypothesis" in report
    assert "Test problem statement" in report
    assert "method1" in report
    assert "method2" in report
    assert "Test Experiment" in report
    assert "Test Dataset" in report
    assert "accuracy" in report
    assert "Test Paper" in report