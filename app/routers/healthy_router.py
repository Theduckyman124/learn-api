from fastapi import APIRouter, Depends, HTTPException, status, Query

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/check", response_model=dict)
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy"}