import plotly.graph_objects as go
from typing import List, Dict, Any


class Visualizer:
    def generate_flowchart(self, steps: List[str]) -> str:
        mermaid = "graph TD\n"
        for i, step in enumerate(steps):
            node_id = chr(65 + i)  # A, B, C, ...
            mermaid += f"    {node_id}[{step}]\n"
            if i > 0:
                prev_id = chr(65 + i - 1)
                mermaid += f"    {prev_id} --> {node_id}\n"
        return mermaid

    def generate_architecture(self, agents: List[Dict[str, str]]) -> str:
        mermaid = "graph TB\n"
        mermaid += "    Orchestrator[协调器]\n"
        for i, agent in enumerate(agents):
            node_id = f"Agent{i}"
            mermaid += f"    {node_id}[{agent['name']}]\n"
            mermaid += f"    Orchestrator --> {node_id}\n"
        return mermaid

    def generate_chart(self, data: Dict[str, Any], chart_type: str = "bar") -> go.Figure:
        if chart_type == "bar":
            fig = go.Figure(data=[
                go.Bar(x=list(data.keys()), y=list(data.values()))
            ])
        elif chart_type == "pie":
            fig = go.Figure(data=[
                go.Pie(labels=list(data.keys()), values=list(data.values()))
            ])
        else:
            fig = go.Figure()

        fig.update_layout(title="Research Results")
        return fig

    def save_chart(self, fig: go.Figure, filename: str):
        fig.write_html(f"{filename}.html")
