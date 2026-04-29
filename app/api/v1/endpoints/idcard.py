from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.v1.schemas.idcard import IdCardInfoBase, IDCardInfoResponse
from app.repositories.idcard import get_all_idcard_infos, extract_idcard_info, delete_idcard_info, insert_idcard_info
from app.core.security import get_current_user

router = APIRouter(prefix="/idcard_extractor", tags=["idcard_extractor"], dependencies=[Depends(get_current_user)])

@router.post("/idcard-info", response_model=IdCardInfoBase)
async def read_idcard_infos(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    content = await file.read()
    idcard_info =  await extract_idcard_info(content)

    if not idcard_info:
        raise HTTPException(status_code=400, detail="Failed to extract ID card information")
    
    return idcard_info

@router.post("/save-idcard-info", response_model=IDCardInfoResponse)
async def save_idcard_info(idcard_info: IdCardInfoBase, db: AsyncSession = Depends(get_db)):
    new_idcard_info = await insert_idcard_info(db, idcard_info.dict())
    
    if not new_idcard_info:
        raise HTTPException(status_code=400, detail="Failed to save ID card information")

    return new_idcard_info  

@router.get("/all-idcard-infos", response_model=list[IDCardInfoResponse])
async def get_all_idcard_infos_endpoint(db: AsyncSession = Depends(get_db)):
    idcard_infos = await get_all_idcard_infos(db)

    if not idcard_infos:
        raise HTTPException(status_code=404, detail="No ID card information found")

    return idcard_infos

@router.delete("/delete-idcard-info")
async def delete_idcard_info_endpoint(idcard_info_id: int, db: AsyncSession = Depends(get_db)):
    success = await delete_idcard_info(db, idcard_info_id)

    if not success:
        raise HTTPException(status_code=404, detail="ID card information not found")

    return {"message": "ID card information deleted successfully"}