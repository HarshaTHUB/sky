import asyncio
import time
from fastapi import WebSocket, WebSocketDisconnect
from langchain_openai import ChatOpenAI

async def interview_handler(websocket: WebSocket, candidate_id: int):
    await websocket.accept()
    llm = ChatOpenAI(model="gpt-4o")
    
    # Example Technical Questions based on role
    questions = [
        "Explain the difference between a list and a tuple in Python.",
        "What is the use of 'self' in Python classes?"
    ]

    try:
        for q in questions:
            await websocket.send_json({"question": q, "timeout": 30})
            
            try:
                # Enforce 30s timeout on backend
                start_time = time.time()
                answer = await asyncio.wait_for(websocket.receive_text(), timeout=30.0)
                
                # Evaluation Logic (Interview Agent)
                eval_resp = await llm.ainvoke(f"Score this answer (1-10) for the question: {q}\nAnswer: {answer}")
                
                # Store in persistence (Long-term memory) logic would go here
                await websocket.send_json({"status": "received", "score": eval_resp.content})
                
            except asyncio.TimeoutError:
                await websocket.send_json({"status": "timeout", "message": "30 seconds exceeded!"})
                continue
                
        await websocket.send_text("Interview Complete")
        await websocket.close()

    except WebSocketDisconnect:
        pass
