from fastapi import APIRouter
from .tools.download_url import download_url

router = APIRouter(prefix="/url")

@router.get("/download")
def download(url: str):
    download_url(url)
    return {"status": "done"}