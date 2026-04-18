from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

class ATSResult(BaseModel):
    score: float = Field(description="ATS match score 0-100")
    reasoning: str = Field(description="Reasoning for the score based on JD")

class ATSAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0)

    async def run(self, resume_text: str, jd: str):
        # Logic for ATS scoring using structured output
        structured_llm = self.llm.with_structured_output(ATSResult)
        
        prompt = f"""
        Evaluate the following resume against the job description.
        JD: {jd}
        Resume: {resume_text}
        """
        
        result = await structured_llm.ainvoke(prompt)
        decision = "PASS" if result.score >= 80 else "REJECT"

        return {
            "ats_score": result.score,
            "decision": decision,
            "reasoning": result.reasoning
        }
