from typing import List
from ..models.schemas import Literature, Hypothesis
from ..services.mimo_client import MiMoClient

class HypothesisAgent:
    def __init__(self, mimo_client: MiMoClient):
        self.mimo_client = mimo_client
    
    async def generate(self, literature_list: List[Literature], domain: str = "computer science") -> Hypothesis:
        context = f"Domain: {domain}\n\nRelevant Literature:\n"
        for lit in literature_list[:5]:
            context += f"- {lit.title}: {lit.abstract[:200]}...\n"
        
        prompt = f"""基于以下文献，请生成一个创新性的科学假设。

{context}

请按以下格式输出：
标题：[假设标题]
问题：[待解决的问题]
理由：[假设的理论依据]
验证方法：[如何验证这个假设]
预期结果：[预期的实验结果]"""
        
        response = await self.mimo_client.generate_hypothesis(prompt)
        return self._parse_hypothesis(response, literature_list)
    
    def _parse_hypothesis(self, response: str, literature_list: List[Literature]) -> Hypothesis:
        lines = response.strip().split("\n")
        title = ""
        problem = ""
        rationale = ""
        methods = []
        
        for line in lines:
            if line.startswith("标题："):
                title = line.replace("标题：", "").strip()
            elif line.startswith("问题："):
                problem = line.replace("问题：", "").strip()
            elif line.startswith("理由："):
                rationale = line.replace("理由：", "").strip()
            elif line.startswith("验证方法："):
                methods = [m.strip() for m in line.replace("验证方法：", "").split("、")]
        
        return Hypothesis(
            title=title or "Generated Hypothesis",
            problem=problem or "Research problem",
            rationale=rationale or "Based on literature analysis",
            methods=methods or ["empirical validation"],
            references=[lit.url for lit in literature_list[:3]]
        )