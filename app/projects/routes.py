from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from . import schemas, service
from app.dbx import get_db

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("/add-project", response_model=schemas.ProjectOut)
async def add_project(data: schemas.ProjectCreate, db: AsyncSession = Depends(get_db)):
    return await service.add_project(db, data)

@router.get("/list-project", response_model=list[schemas.ProjectList])
async def get_project_list(db: AsyncSession = Depends(get_db)):
    return await service.get_project_list(db)

@router.get("/edit-project/{project_id}", response_model=schemas.ProjectOut)
async def get_project_details(project_id: int, db: AsyncSession = Depends(get_db)):
    project = await service.get_project_details(db, project_id)
    if not project:
        raise HTTPException(404, "Project not found.")
    return project

@router.put("/update-project-details/{project_id}", response_model=schemas.ProjectOut)
async def update_project_details(project_id, data: schemas.ProjectUpdate, db: AsyncSession = Depends(get_db)):
    updated_project = await service.update_project_details(db, project_id, data)

    if not updated_project:
        raise HTTPException(404, "Project not found.")
    return updated_project


@router.put("/project/{project_id}/{project_live_status}", response_model=schemas.ProjectOut)
async def update_project_status_routes(project_id: int, project_live_status: bool, db: AsyncSession = Depends(get_db)):
    updated_project = await service.update_project_status(db, project_id, project_live_status)
    if not updated_project:
        raise HTTPException(404, "Project not found")
    return updated_project


@router.put("/delete-project/{project_id}", response_model=schemas.ProjectOut)
async def delete_project(project_id: int, db: AsyncSession = Depends(get_db)):
    deleted_project = await service.delete_project(db, project_id)

    if not deleted_project:
        raise HTTPException(404, "Project not found.")
    return deleted_project