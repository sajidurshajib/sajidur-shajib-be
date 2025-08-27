import os
import dotenv
from fastapi import FastAPI
from src.query import get_notion_database_data
from src.schemas.company import NotionResponse

app = FastAPI(title="Sajidur's Portfolio API", version="1.0.0")

dotenv.load_dotenv()

COMPANY_DATABASE_ID = os.getenv("COMPANY_DATABASE_ID")
NOTION_TOKEN = os.getenv("NOTION_TOKEN")

@app.get("/")
async def get_basic():
    return {"message": "Welcome to Sajidur's Portfolio API"}

@app.get("/skills")
async def get_skills():
    return {"message": "List of skills"}

@app.get("/companies", response_model=NotionResponse)
async def get_companies():
    data = await get_notion_database_data(COMPANY_DATABASE_ID, NOTION_TOKEN)
    return data

@app.get("/projects")
async def get_projects():
    return {"message": "List of projects"}
