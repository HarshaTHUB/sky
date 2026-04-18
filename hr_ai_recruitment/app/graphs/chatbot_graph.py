from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

@tool
def get_candidate_details(email: str):
    """Queries the DB for candidate stage and interview scores."""
    # Grounded query to PostgreSQL
    return f"Candidate {email} is in the 'Technical' stage with an ATS score of 85%."

class HRChatbot:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0)
        self.tools = [get_candidate_details]
        self.llm_with_tools = self.llm.bind_tools(self.tools)

    async def handle_query(self, query: str):
        # Multi-agent pattern: Tools prevent hallucination
        response = await self.llm_with_tools.ainvoke(query)
        
        if response.tool_calls:
            # Execute tool logic here
            return f"Tool result for {query}"
        
        return response.content
