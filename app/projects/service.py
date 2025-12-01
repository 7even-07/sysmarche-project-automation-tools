from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
import json

from .models import Projects
from .schemas import ProjectCreate, ProjectList, ProjectUpdate
from app.redis_client import redis_client

CACHE_KEY = "projects: {}"
CACHE_LIST = "project_list"


# create
async def add_project(db: AsyncSession, data: ProjectCreate):
    payload = data.dict()
    payload["live_url"] = str(payload["live_url"])
    project = Projects(**payload)
    db.add(project)
    await db.commit()
    await db.refresh(project)

    # invalidate cache
    await redis_client.delete(CACHE_LIST)
    await redis_client.delete(CACHE_KEY.format(project.id))

    return project

# List all projects (cached)
async def get_project_list(db: AsyncSession):
    cached = await redis_client.get(CACHE_LIST)
    if cached:
        return json.loads(cached)  # already ready-to-send JSON

    result = await db.execute(
        select(Projects).where(Projects.is_delete == False)
    )
    projects = result.scalars().all()
    data = [ProjectList.from_orm(p).dict() for p in projects]

    await redis_client.set(CACHE_LIST, json.dumps(data), ex=36000)
    return data



# get a single project with caching
async def get_project_details(db: AsyncSession, project_id: int):
    cache_key = CACHE_KEY.format(project_id)
    cached = await redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    project = await db.get(Projects, project_id)
    if not project:
        return None
    
    # save to redis
    await redis_client.set(cache_key, json.dumps([
        {
            "id": project.id,
            "client_name": project.client_name,
            "whatsapp_no": project.whatsapp_no,
            "mobile_no": project.mobile_no,
            "email_addr": project.email_addr,
            "project_name": project.project_name,
            "project_logo": project.project_logo,
            "live_url": project.live_url,
            "renewal_date":  str(project.renewal_date.isoformat()) if project.renewal_date else None,
            "is_project_live": project.is_project_live,
            "addedon": str(project.addedon.isoformat()) if project.addedon else None
        }
    ]))

    return project

# edit project details
async def update_project_details(db: AsyncSession, project_id: int, data: ProjectUpdate):
    project = await db.get(Projects, project_id)

    if not project:
        return None
    
    updated_data = data.dict(exclude_unset=True)

    if "live_url" in updated_data and updated_data["live_url"]:
        updated_data["live_url"] = str(updated_data["live_url"])
    
    for field, value in updated_data.items():
        setattr(project, field, value)
    
    project.modifiedon = datetime.now()

    await db.commit()
    await db.refresh(project)

    await redis_client.delete(CACHE_LIST)
    await redis_client.delete(CACHE_KEY.format(project_id))

    return project

# make project up/down
async def update_project_status(db: AsyncSession, project_id: int, project_live_status: bool):
    project = await db.get(Projects, project_id)
    if not project:
        return None
    
    project.is_project_live = project_live_status
    project.modifiedon = datetime.now()

    await db.commit()
    await redis_client.delete(CACHE_KEY.format(project_id))
    await redis_client.delete(CACHE_LIST)

    return project

# delte project
async def delete_project(db: AsyncSession, project_id: int):
    project = await db.get(Projects, project_id)
    
    if not project:
        return None
    project.is_active = False
    project.is_delete = True
    project.modifiedon = datetime.now()

    await db.commit()
    await db.refresh(project)
    
    await redis_client.delete(CACHE_KEY.format(project_id))
    await redis_client.delete(CACHE_LIST)

    return project
    



