from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/pets/')
async def get_pets(db: Session = Depends(get_db)):
    try:
        return await service.get_pets(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/pets/')
async def post_pets(raw_data: schemas.PostPets, db: Session = Depends(get_db)):
    try:
        return await service.post_pets(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/pets/id/')
async def delete_pets_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_pets_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/veterinarians/')
async def post_veterinarians(raw_data: schemas.PostVeterinarians, db: Session = Depends(get_db)):
    try:
        return await service.post_veterinarians(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/veterinarians/id/')
async def delete_veterinarians_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_veterinarians_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/reminders/')
async def post_reminders(raw_data: schemas.PostReminders, db: Session = Depends(get_db)):
    try:
        return await service.post_reminders(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/reminders/id/')
async def delete_reminders_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_reminders_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/appointments/')
async def post_appointments(raw_data: schemas.PostAppointments, db: Session = Depends(get_db)):
    try:
        return await service.post_appointments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/appointments/id/')
async def delete_appointments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_appointments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/medical_records/')
async def post_medical_records(raw_data: schemas.PostMedicalRecords, db: Session = Depends(get_db)):
    try:
        return await service.post_medical_records(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/medical_records/id/')
async def delete_medical_records_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_medical_records_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vaccinations/id/')
async def get_vaccinations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vaccinations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vaccinations/id/')
async def put_vaccinations_id(raw_data: schemas.PutVaccinationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_vaccinations_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vaccinations/')
async def get_vaccinations(db: Session = Depends(get_db)):
    try:
        return await service.get_vaccinations(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vaccinations/')
async def post_vaccinations(raw_data: schemas.PostVaccinations, db: Session = Depends(get_db)):
    try:
        return await service.post_vaccinations(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vaccinations/id/')
async def delete_vaccinations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vaccinations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/')
async def get_appointments(db: Session = Depends(get_db)):
    try:
        return await service.get_appointments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/id/')
async def get_appointments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_appointments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/appointments/id/')
async def put_appointments_id(raw_data: schemas.PutAppointmentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_appointments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reminders/')
async def get_reminders(db: Session = Depends(get_db)):
    try:
        return await service.get_reminders(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reminders/id/')
async def get_reminders_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_reminders_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/reminders/id/')
async def put_reminders_id(raw_data: schemas.PutRemindersId, db: Session = Depends(get_db)):
    try:
        return await service.put_reminders_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/medical_records/')
async def get_medical_records(db: Session = Depends(get_db)):
    try:
        return await service.get_medical_records(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/medical_records/id/')
async def get_medical_records_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_medical_records_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/medical_records/id/')
async def put_medical_records_id(raw_data: schemas.PutMedicalRecordsId, db: Session = Depends(get_db)):
    try:
        return await service.put_medical_records_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/veterinarians/')
async def get_veterinarians(db: Session = Depends(get_db)):
    try:
        return await service.get_veterinarians(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/veterinarians/id/')
async def get_veterinarians_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_veterinarians_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/veterinarians/id/')
async def put_veterinarians_id(raw_data: schemas.PutVeterinariansId, db: Session = Depends(get_db)):
    try:
        return await service.put_veterinarians_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/pets/id/')
async def get_pets_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_pets_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/pets/id/')
async def put_pets_id(raw_data: schemas.PutPetsId, db: Session = Depends(get_db)):
    try:
        return await service.put_pets_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

