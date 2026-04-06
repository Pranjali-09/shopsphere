from fastapi import APIRouter, Depends
from app.api.deps import get_current_user, require_role

router = APIRouter()

@router.get("/")
async def get_products(user=Depends(get_current_user)):
    return {"message": "All users can see products"}

@router.post("/")
async def create_product(user=Depends(require_role("admin"))):
    return {"message": "Only admin can create product"}