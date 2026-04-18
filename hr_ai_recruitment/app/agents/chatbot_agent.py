from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from sqlalchemy import select
from app.models.candidate import Candidate
from app.core.database import AsyncSessionLocal

@tool
async def get_candidate_details(email: str):
    """Queries the DB for candidate stage and interview scores."""
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Candidate).where(Candidate.email == email))
        candidate = result.scalar_one_or_none()
        if not candidate:
            return f"No candidate found with email: {email}"
        return f"Candidate {candidate.name} is in the '{candidate.stage}' stage with an ATS score of {candidate.ats_score}%."

class HRChatbot:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0)
        self.tools = [get_candidate_details]
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    async def handle_query(self, query: str):
        # Multi-agent pattern: Tools prevent hallucination
        response = await self.llm_with_tools.ainvoke(query)
        
        if response.tool_calls:
            # Logic to handle tool output execution would go here
            return f"Querying system for: {query}..."
        
        return response.content
