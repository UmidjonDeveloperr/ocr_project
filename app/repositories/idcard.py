from sqlalchemy import select
from app.serivices.ocr_service import OCRService
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.idcard_infos import IdCardInfos

ocr_service = OCRService()

async def insert_idcard_info(db: AsyncSession, idcard_info: dict):
    new_idcard_info = IdCardInfos(
        surname=idcard_info.get("surname"),
        name=idcard_info.get("name"),
        patronymic=idcard_info.get("patronymic"),
        gender=idcard_info.get("gender"),
        card_number=idcard_info.get("card_number"),
        date_of_birth=idcard_info.get("date_of_birth"),
        date_of_issue=idcard_info.get("date_of_issue"),
        date_of_expiry=idcard_info.get("date_of_expiry")
    )

    db.add(new_idcard_info)
    await db.commit()
    await db.refresh(new_idcard_info)

    return new_idcard_info

async def get_all_idcard_infos(db: AsyncSession):
    idcard_infos = await db.execute(select(IdCardInfos))
    return idcard_infos.scalars().all()

async def extract_idcard_info(image_input):
    return ocr_service.idcard_extract(image_input)

async def delete_idcard_info(db: AsyncSession, idcard_info_id: int):
    idcard_info = await db.get(IdCardInfos, idcard_info_id)
    if idcard_info:
        await db.delete(idcard_info)
        await db.commit()
        return True
    return False