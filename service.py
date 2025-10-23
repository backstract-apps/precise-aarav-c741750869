from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_pets(db: Session):

    query = db.query(models.Pets)

    pets_all = query.all()
    pets_all = [new_data.to_dict() for new_data in pets_all] if pets_all else pets_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_all": pets_all},
    }
    return res


async def post_pets(db: Session, raw_data: schemas.PostPets):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    species: str = raw_data.species
    breed: str = raw_data.breed
    date_of_birth: datetime.date = raw_data.date_of_birth
    gender: str = raw_data.gender
    microchip_number: str = raw_data.microchip_number
    weight_kg: float = raw_data.weight_kg
    color: str = raw_data.color
    profile_picture_url: str = raw_data.profile_picture_url
    status: str = raw_data.status
    is_deceased: int = raw_data.is_deceased
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "breed": breed,
        "color": color,
        "gender": gender,
        "status": status,
        "species": species,
        "user_id": user_id,
        "weight_kg": weight_kg,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_deceased": is_deceased,
        "date_of_birth": date_of_birth,
        "microchip_number": microchip_number,
        "profile_picture_url": profile_picture_url,
    }
    new_pets = models.Pets(**record_to_be_added)
    db.add(new_pets)
    db.commit()
    db.refresh(new_pets)
    pets_inserted_record = new_pets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_inserted_record": pets_inserted_record},
    }
    return res


async def delete_pets_id(db: Session, id: int):

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pets_deleted = record_to_delete.to_dict()
    else:
        pets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_deleted": pets_deleted},
    }
    return res


async def post_veterinarians(db: Session, raw_data: schemas.PostVeterinarians):
    clinic_name: str = raw_data.clinic_name
    vet_name: str = raw_data.vet_name
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    website: str = raw_data.website
    notes: str = raw_data.notes
    is_preferred: int = raw_data.is_preferred
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "notes": notes,
        "phone": phone,
        "address": address,
        "website": website,
        "vet_name": vet_name,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "clinic_name": clinic_name,
        "is_preferred": is_preferred,
    }
    new_veterinarians = models.Veterinarians(**record_to_be_added)
    db.add(new_veterinarians)
    db.commit()
    db.refresh(new_veterinarians)
    veterinarians_inserted_record = new_veterinarians.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"veterinarians_inserted_record": veterinarians_inserted_record},
    }
    return res


async def delete_veterinarians_id(db: Session, id: int):

    query = db.query(models.Veterinarians)
    query = query.filter(and_(models.Veterinarians.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        veterinarians_deleted = record_to_delete.to_dict()
    else:
        veterinarians_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"veterinarians_deleted": veterinarians_deleted},
    }
    return res


async def post_reminders(db: Session, raw_data: schemas.PostReminders):
    user_id: int = raw_data.user_id
    pet_id: int = raw_data.pet_id
    reminder_type: str = raw_data.reminder_type
    reminder_date: str = raw_data.reminder_date
    frequency: str = raw_data.frequency
    message: str = raw_data.message
    notification_method: str = raw_data.notification_method
    is_recurring: int = raw_data.is_recurring
    is_completed: int = raw_data.is_completed
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "pet_id": pet_id,
        "message": message,
        "user_id": user_id,
        "frequency": frequency,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_completed": is_completed,
        "is_recurring": is_recurring,
        "reminder_date": reminder_date,
        "reminder_type": reminder_type,
        "notification_method": notification_method,
    }
    new_reminders = models.Reminders(**record_to_be_added)
    db.add(new_reminders)
    db.commit()
    db.refresh(new_reminders)
    reminders_inserted_record = new_reminders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_inserted_record": reminders_inserted_record},
    }
    return res


async def delete_reminders_id(db: Session, id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reminders_deleted = record_to_delete.to_dict()
    else:
        reminders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_deleted": reminders_deleted},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    pet_id: int = raw_data.pet_id
    user_id: int = raw_data.user_id
    veterinarian_id: int = raw_data.veterinarian_id
    appointment_time: str = raw_data.appointment_time
    reason: str = raw_data.reason
    location: str = raw_data.location
    status: str = raw_data.status
    notes: str = raw_data.notes
    cancellation_reason: str = raw_data.cancellation_reason
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "pet_id": pet_id,
        "reason": reason,
        "status": status,
        "user_id": user_id,
        "location": location,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "veterinarian_id": veterinarian_id,
        "appointment_time": appointment_time,
        "cancellation_reason": cancellation_reason,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def post_medical_records(db: Session, raw_data: schemas.PostMedicalRecords):
    pet_id: int = raw_data.pet_id
    veterinarian_id: int = raw_data.veterinarian_id
    record_date: str = raw_data.record_date
    visit_type: str = raw_data.visit_type
    diagnosis: str = raw_data.diagnosis
    treatment: str = raw_data.treatment
    notes: str = raw_data.notes
    attachment_url: str = raw_data.attachment_url
    created_by: int = raw_data.created_by
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "pet_id": pet_id,
        "diagnosis": diagnosis,
        "treatment": treatment,
        "created_at": created_at,
        "created_by": created_by,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "visit_type": visit_type,
        "record_date": record_date,
        "attachment_url": attachment_url,
        "veterinarian_id": veterinarian_id,
    }
    new_medical_records = models.MedicalRecords(**record_to_be_added)
    db.add(new_medical_records)
    db.commit()
    db.refresh(new_medical_records)
    medical_records_inserted_record = new_medical_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"medical_records_inserted_record": medical_records_inserted_record},
    }
    return res


async def delete_medical_records_id(db: Session, id: int):

    query = db.query(models.MedicalRecords)
    query = query.filter(and_(models.MedicalRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        medical_records_deleted = record_to_delete.to_dict()
    else:
        medical_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"medical_records_deleted": medical_records_deleted},
    }
    return res


async def get_vaccinations_id(db: Session, id: int):

    query = db.query(models.Vaccinations)
    query = query.filter(and_(models.Vaccinations.id == id))

    vaccinations_one = query.first()

    vaccinations_one = (
        (
            vaccinations_one.to_dict()
            if hasattr(vaccinations_one, "to_dict")
            else vars(vaccinations_one)
        )
        if vaccinations_one
        else vaccinations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vaccinations_one": vaccinations_one},
    }
    return res


async def put_vaccinations_id(db: Session, raw_data: schemas.PutVaccinationsId):
    id: int = raw_data.id
    pet_id: int = raw_data.pet_id
    veterinarian_id: int = raw_data.veterinarian_id
    vaccine_name: str = raw_data.vaccine_name
    vaccination_date: datetime.date = raw_data.vaccination_date
    next_due_date: datetime.date = raw_data.next_due_date
    batch_number: str = raw_data.batch_number
    dosage_ml: float = raw_data.dosage_ml
    notes: str = raw_data.notes
    is_administered: int = raw_data.is_administered
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Vaccinations)
    query = query.filter(and_(models.Vaccinations.id == id))
    vaccinations_edited_record = query.first()

    if vaccinations_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "pet_id": pet_id,
            "dosage_ml": dosage_ml,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "batch_number": batch_number,
            "vaccine_name": vaccine_name,
            "next_due_date": next_due_date,
            "is_administered": is_administered,
            "veterinarian_id": veterinarian_id,
            "vaccination_date": vaccination_date,
        }.items():
            setattr(vaccinations_edited_record, key, value)

        db.commit()
        db.refresh(vaccinations_edited_record)

        vaccinations_edited_record = (
            vaccinations_edited_record.to_dict()
            if hasattr(vaccinations_edited_record, "to_dict")
            else vars(vaccinations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vaccinations_edited_record": vaccinations_edited_record},
    }
    return res


async def get_vaccinations(db: Session):

    query = db.query(models.Vaccinations)

    vaccinations_all = query.all()
    vaccinations_all = (
        [new_data.to_dict() for new_data in vaccinations_all]
        if vaccinations_all
        else vaccinations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vaccinations_all": vaccinations_all},
    }
    return res


async def post_vaccinations(db: Session, raw_data: schemas.PostVaccinations):
    pet_id: int = raw_data.pet_id
    veterinarian_id: int = raw_data.veterinarian_id
    vaccine_name: str = raw_data.vaccine_name
    vaccination_date: datetime.date = raw_data.vaccination_date
    next_due_date: datetime.date = raw_data.next_due_date
    batch_number: str = raw_data.batch_number
    dosage_ml: float = raw_data.dosage_ml
    notes: str = raw_data.notes
    is_administered: int = raw_data.is_administered
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "pet_id": pet_id,
        "dosage_ml": dosage_ml,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "batch_number": batch_number,
        "vaccine_name": vaccine_name,
        "next_due_date": next_due_date,
        "is_administered": is_administered,
        "veterinarian_id": veterinarian_id,
        "vaccination_date": vaccination_date,
    }
    new_vaccinations = models.Vaccinations(**record_to_be_added)
    db.add(new_vaccinations)
    db.commit()
    db.refresh(new_vaccinations)
    vaccinations_inserted_record = new_vaccinations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vaccinations_inserted_record": vaccinations_inserted_record},
    }
    return res


async def delete_vaccinations_id(db: Session, id: int):

    query = db.query(models.Vaccinations)
    query = query.filter(and_(models.Vaccinations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vaccinations_deleted = record_to_delete.to_dict()
    else:
        vaccinations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vaccinations_deleted": vaccinations_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    last_login_at: str = raw_data.last_login_at
    is_verified: int = raw_data.is_verified
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "status": status,
        "is_active": is_active,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "phone_number": phone_number,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    last_login_at: str = raw_data.last_login_at
    is_verified: int = raw_data.is_verified
    is_active: int = raw_data.is_active
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "is_active": is_active,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "phone_number": phone_number,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    pet_id: int = raw_data.pet_id
    user_id: int = raw_data.user_id
    veterinarian_id: int = raw_data.veterinarian_id
    appointment_time: str = raw_data.appointment_time
    reason: str = raw_data.reason
    location: str = raw_data.location
    status: str = raw_data.status
    notes: str = raw_data.notes
    cancellation_reason: str = raw_data.cancellation_reason
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "pet_id": pet_id,
            "reason": reason,
            "status": status,
            "user_id": user_id,
            "location": location,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "veterinarian_id": veterinarian_id,
            "appointment_time": appointment_time,
            "cancellation_reason": cancellation_reason,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def get_reminders(db: Session):

    query = db.query(models.Reminders)

    reminders_all = query.all()
    reminders_all = (
        [new_data.to_dict() for new_data in reminders_all]
        if reminders_all
        else reminders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_all": reminders_all},
    }
    return res


async def get_reminders_id(db: Session, id: int):

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))

    reminders_one = query.first()

    reminders_one = (
        (
            reminders_one.to_dict()
            if hasattr(reminders_one, "to_dict")
            else vars(reminders_one)
        )
        if reminders_one
        else reminders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_one": reminders_one},
    }
    return res


async def put_reminders_id(db: Session, raw_data: schemas.PutRemindersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    pet_id: int = raw_data.pet_id
    reminder_type: str = raw_data.reminder_type
    reminder_date: str = raw_data.reminder_date
    frequency: str = raw_data.frequency
    message: str = raw_data.message
    notification_method: str = raw_data.notification_method
    is_recurring: int = raw_data.is_recurring
    is_completed: int = raw_data.is_completed
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Reminders)
    query = query.filter(and_(models.Reminders.id == id))
    reminders_edited_record = query.first()

    if reminders_edited_record:
        for key, value in {
            "id": id,
            "pet_id": pet_id,
            "message": message,
            "user_id": user_id,
            "frequency": frequency,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_completed": is_completed,
            "is_recurring": is_recurring,
            "reminder_date": reminder_date,
            "reminder_type": reminder_type,
            "notification_method": notification_method,
        }.items():
            setattr(reminders_edited_record, key, value)

        db.commit()
        db.refresh(reminders_edited_record)

        reminders_edited_record = (
            reminders_edited_record.to_dict()
            if hasattr(reminders_edited_record, "to_dict")
            else vars(reminders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reminders_edited_record": reminders_edited_record},
    }
    return res


async def get_medical_records(db: Session):

    query = db.query(models.MedicalRecords)

    medical_records_all = query.all()
    medical_records_all = (
        [new_data.to_dict() for new_data in medical_records_all]
        if medical_records_all
        else medical_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"medical_records_all": medical_records_all},
    }
    return res


async def get_medical_records_id(db: Session, id: int):

    query = db.query(models.MedicalRecords)
    query = query.filter(and_(models.MedicalRecords.id == id))

    medical_records_one = query.first()

    medical_records_one = (
        (
            medical_records_one.to_dict()
            if hasattr(medical_records_one, "to_dict")
            else vars(medical_records_one)
        )
        if medical_records_one
        else medical_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"medical_records_one": medical_records_one},
    }
    return res


async def put_medical_records_id(db: Session, raw_data: schemas.PutMedicalRecordsId):
    id: int = raw_data.id
    pet_id: int = raw_data.pet_id
    veterinarian_id: int = raw_data.veterinarian_id
    record_date: str = raw_data.record_date
    visit_type: str = raw_data.visit_type
    diagnosis: str = raw_data.diagnosis
    treatment: str = raw_data.treatment
    notes: str = raw_data.notes
    attachment_url: str = raw_data.attachment_url
    created_by: int = raw_data.created_by
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.MedicalRecords)
    query = query.filter(and_(models.MedicalRecords.id == id))
    medical_records_edited_record = query.first()

    if medical_records_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "pet_id": pet_id,
            "diagnosis": diagnosis,
            "treatment": treatment,
            "created_at": created_at,
            "created_by": created_by,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "visit_type": visit_type,
            "record_date": record_date,
            "attachment_url": attachment_url,
            "veterinarian_id": veterinarian_id,
        }.items():
            setattr(medical_records_edited_record, key, value)

        db.commit()
        db.refresh(medical_records_edited_record)

        medical_records_edited_record = (
            medical_records_edited_record.to_dict()
            if hasattr(medical_records_edited_record, "to_dict")
            else vars(medical_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"medical_records_edited_record": medical_records_edited_record},
    }
    return res


async def get_veterinarians(db: Session):

    query = db.query(models.Veterinarians)

    veterinarians_all = query.all()
    veterinarians_all = (
        [new_data.to_dict() for new_data in veterinarians_all]
        if veterinarians_all
        else veterinarians_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"veterinarians_all": veterinarians_all},
    }
    return res


async def get_veterinarians_id(db: Session, id: int):

    query = db.query(models.Veterinarians)
    query = query.filter(and_(models.Veterinarians.id == id))

    veterinarians_one = query.first()

    veterinarians_one = (
        (
            veterinarians_one.to_dict()
            if hasattr(veterinarians_one, "to_dict")
            else vars(veterinarians_one)
        )
        if veterinarians_one
        else veterinarians_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"veterinarians_one": veterinarians_one},
    }
    return res


async def put_veterinarians_id(db: Session, raw_data: schemas.PutVeterinariansId):
    id: int = raw_data.id
    clinic_name: str = raw_data.clinic_name
    vet_name: str = raw_data.vet_name
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    website: str = raw_data.website
    notes: str = raw_data.notes
    is_preferred: int = raw_data.is_preferred
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Veterinarians)
    query = query.filter(and_(models.Veterinarians.id == id))
    veterinarians_edited_record = query.first()

    if veterinarians_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "notes": notes,
            "phone": phone,
            "address": address,
            "website": website,
            "vet_name": vet_name,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "clinic_name": clinic_name,
            "is_preferred": is_preferred,
        }.items():
            setattr(veterinarians_edited_record, key, value)

        db.commit()
        db.refresh(veterinarians_edited_record)

        veterinarians_edited_record = (
            veterinarians_edited_record.to_dict()
            if hasattr(veterinarians_edited_record, "to_dict")
            else vars(veterinarians_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"veterinarians_edited_record": veterinarians_edited_record},
    }
    return res


async def get_pets_id(db: Session, id: int):

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))

    pets_one = query.first()

    pets_one = (
        (pets_one.to_dict() if hasattr(pets_one, "to_dict") else vars(pets_one))
        if pets_one
        else pets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_one": pets_one},
    }
    return res


async def put_pets_id(db: Session, raw_data: schemas.PutPetsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    species: str = raw_data.species
    breed: str = raw_data.breed
    date_of_birth: datetime.date = raw_data.date_of_birth
    gender: str = raw_data.gender
    microchip_number: str = raw_data.microchip_number
    weight_kg: float = raw_data.weight_kg
    color: str = raw_data.color
    profile_picture_url: str = raw_data.profile_picture_url
    status: str = raw_data.status
    is_deceased: int = raw_data.is_deceased
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Pets)
    query = query.filter(and_(models.Pets.id == id))
    pets_edited_record = query.first()

    if pets_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "breed": breed,
            "color": color,
            "gender": gender,
            "status": status,
            "species": species,
            "user_id": user_id,
            "weight_kg": weight_kg,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_deceased": is_deceased,
            "date_of_birth": date_of_birth,
            "microchip_number": microchip_number,
            "profile_picture_url": profile_picture_url,
        }.items():
            setattr(pets_edited_record, key, value)

        db.commit()
        db.refresh(pets_edited_record)

        pets_edited_record = (
            pets_edited_record.to_dict()
            if hasattr(pets_edited_record, "to_dict")
            else vars(pets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pets_edited_record": pets_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res
