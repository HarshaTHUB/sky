from fastapi import FastAPI
from app.api.routes import ats, interview, screening, scheduling, chatbot
from app.websocket import interview_ws, chatbot_ws

app = FastAPI(title="AI HR Recruitment System")

# REST Routes
app.include_router(ats.router, prefix="/ats")
app.include_router(interview.router, prefix="/interview")
app.include_router(screening.router, prefix="/screening")
app.include_router(scheduling.router, prefix="/schedule")
app.include_router(chatbot.router, prefix="/chatbot")

# WebSocket Routes
app.add_api_websocket_route("/ws/interview/{candidate_id}", interview_ws.interview_handler)
