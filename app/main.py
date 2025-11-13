from fastapi import FastAPI
from app.tickets import router as tickets_router
from app.db import init_db
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ticket-service")
app.include_router(tickets_router, prefix="/tickets", tags=["tickets"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/")
async def root():
    return {"service": "ticket-service"}