import arxiv
import httpx
from typing import List, Optional
from ..models.schemas import Literature

class LiteratureAgent:
    def __init__(self, github_token: Optional[str] = None):
        self.github_token = github_token
    
    async def search_arxiv(self, query: str, max_results: int = 10) -> List[Literature]:
        client = arxiv.Client()
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )
        
        results = []
        for r in client.results(search):
            results.append(Literature(
                title=r.title,
                authors=[a.name for a in r.authors],
                abstract=r.summary,
                url=r.entry_id,
                source="arxiv"
            ))
        return results
    
    async def search_github(self, query: str, max_results: int = 10) -> List[Literature]:
        if not self.github_token:
            return []
        
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://api.github.com/search/repositories",
                headers={"Authorization": f"token {self.github_token}"},
                params={"q": query, "per_page": max_results}
            )
            response.raise_for_status()
            data = response.json()
            
            results = []
            for repo in data.get("items", []):
                results.append(Literature(
                    title=repo["name"],
                    authors=[repo["owner"]["login"]],
                    abstract=repo.get("description", ""),
                    url=repo["html_url"],
                    source="github"
                ))
            return results
    
    async def extract_key_findings(self, literature: Literature) -> str:
        return f"Title: {literature.title}\nAbstract: {literature.abstract}"