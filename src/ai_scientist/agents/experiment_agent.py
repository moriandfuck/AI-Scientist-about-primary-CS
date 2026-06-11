from ..models.schemas import Hypothesis, Experiment
from ..services.mimo_client import MiMoClient

class ExperimentAgent:
    def __init__(self, mimo_client: MiMoClient):
        self.mimo_client = mimo_client
    
    async def design(self, hypothesis: Hypothesis) -> Experiment:
        prompt = f"""基于以下假设，设计完整的实验方案：

假设标题：{hypothesis.title}
问题：{hypothesis.problem}
验证方法：{', '.join(hypothesis.methods)}

请按以下格式输出：
实验名称：[实验名称]
描述：[实验描述]
数据集：[使用的数据集]
基线方法：[对比方法1、对比方法2]
评估指标：[指标1、指标2]
实现步骤：[步骤1；步骤2；步骤3]
代码示例：[核心代码片段]"""
        
        response = await self.mimo_client.design_experiment(prompt)
        return self._parse_experiment(response, hypothesis.id)
    
    def _parse_experiment(self, response: str, hypothesis_id: str) -> Experiment:
        lines = response.strip().split("\n")
        name = ""
        description = ""
        dataset = ""
        baselines = []
        metrics = []
        steps = []
        implementation = ""
        
        for line in lines:
            if line.startswith("实验名称："):
                name = line.replace("实验名称：", "").strip()
            elif line.startswith("描述："):
                description = line.replace("描述：", "").strip()
            elif line.startswith("数据集："):
                dataset = line.replace("数据集：", "").strip()
            elif line.startswith("基线方法："):
                baselines = [b.strip() for b in line.replace("基线方法：", "").split("、")]
            elif line.startswith("评估指标："):
                metrics = [m.strip() for m in line.replace("评估指标：", "").split("、")]
            elif line.startswith("实现步骤："):
                steps = [s.strip() for s in line.replace("实现步骤：", "").split("；")]
            elif line.startswith("代码示例："):
                implementation = line.replace("代码示例：", "").strip()
        
        return Experiment(
            hypothesis_id=hypothesis_id,
            name=name or "Experiment",
            description=description or "Experiment description",
            dataset=dataset or "Standard dataset",
            baselines=baselines or ["baseline"],
            metrics=metrics or ["accuracy"],
            implementation=implementation
        )