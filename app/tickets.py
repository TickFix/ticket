from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from pydantic import BaseModel
from app.db import AsyncSession, init_db
from app.models import Ticket
from app.s3_utils import s3_client, BUCKET
from sqlalchemy import insert, select
import uuid
import os
from sqlalchemy.ext.asyncio import AsyncSession as SessionClass

router = APIRouter()

class TicketIn(BaseModel):
    category: str
    subcategory: str
    description: str | None

def ticket_to_dict(ticket):
    """Convert Ticket model to dictionary"""
    return {
        "id": ticket.id,
        "user_email": ticket.user_email,
        "category": ticket.category,
        "subcategory": ticket.subcategory,
        "description": ticket.description,
        "attachment_key": ticket.attachment_key,
        "created_at": ticket.created_at.isoformat() if ticket.created_at else None
    }

@router.get("/")
async def list_tickets(user_email: str):
    """List all tickets for a specific user"""
    async with AsyncSession() as session:
        q = await session.execute(
            select(Ticket).where(Ticket.user_email == user_email).order_by(Ticket.created_at.desc())
        )
        tickets = q.scalars().all()
        return [ticket_to_dict(t) for t in tickets]

@router.post("/")
async def create_ticket(payload: TicketIn, user_email: str):
    """Create a new ticket"""
    async with AsyncSession() as session:
        ticket = Ticket(
            user_email=user_email,
            category=payload.category,
            subcategory=payload.subcategory,
            description=payload.description
        )
        session.add(ticket)
        await session.commit()
        await session.refresh(ticket)
        return {"id": ticket.id, "msg": "created."}

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), user_email: str = "unknown"):
    """Upload a file to S3"""
    client = s3_client()
    key = f"{user_email}/{uuid.uuid4().hex}_{file.filename}"
    try:
        client.upload_fileobj(file.file, BUCKET, key)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"key": key, "filename": file.filename}