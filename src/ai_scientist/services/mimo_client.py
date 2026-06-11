import httpx
from typing import Optional, List, Dict, Any
import os

class MiMoClient:
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        self.base_url = base_url or os.getenv("MIMO_API_BASE_URL", "https://open-platform.api.xiaomimimo.com/v1")
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def generate(self, prompt: str, system_prompt: Optional[str] = None, 
                       temperature: float = 0.7, max_tokens: int = 2000) -> str:
        async with httpx.AsyncClient() as client:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            response = await client.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json={
                    "model": "MiMo-7B-RL",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens
                },
                timeout=60.0
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
    
    async def generate_hypothesis(self, context: str) -> str:
        system_prompt = """你是一个计算机领域的科研助手。根据提供的文献和背景信息，生成创新性的科学假设。
要求：1) 假设必须可验证 2) 包含明确的问题陈述 3) 提供验证思路"""
        return await self.generate(context, system_prompt)
    
    async def design_experiment(self, hypothesis: str) -> str:
        system_prompt = """你是一个实验设计专家。根据给定的假设，设计完整的实验方案。
要求：1) 包含数据集选择 2) 基线对比方法 3) 评估指标 4) 实现步骤"""
        return await self.generate(hypothesis, system_prompt)