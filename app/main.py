


#previous code
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth_routes import router as auth_router
from app.api.scan_routes import router as scan_router
from app.api.history_routes import router as history_router
from app.api.chatbot import router as chatbot_router

app = FastAPI(title="UPI Fraud Detection Backend")

# -------------------- CORS --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # OK for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- ROOT (TEST CONNECTION) --------------------
@app.get("/", tags=["Root"])
def root():
    return {"message": "Backend connected successfully"}

# -------------------- ROUTES --------------------
app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(scan_router, prefix="/scan", tags=["Scan"])
app.include_router(history_router, prefix="/history", tags=["History"])
app.include_router(chatbot_router)

