from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Pets(Base):
    __tablename__ = 'pets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    species = Column(String, primary_key=False )
    breed = Column(String, primary_key=False )
    date_of_birth = Column(Date, primary_key=False )
    gender = Column(String, primary_key=False )
    microchip_number = Column(String, primary_key=False )
    weight_kg = Column(Float, primary_key=False )
    color = Column(String, primary_key=False )
    profile_picture_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_deceased = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Veterinarians(Base):
    __tablename__ = 'veterinarians'
    id = Column(Integer, primary_key=True, autoincrement=True )
    clinic_name = Column(String, primary_key=False )
    vet_name = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    website = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    is_preferred = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class MedicalRecords(Base):
    __tablename__ = 'medical_records'
    id = Column(Integer, primary_key=True, autoincrement=True )
    pet_id = Column(Integer, primary_key=False )
    veterinarian_id = Column(Integer, primary_key=False )
    record_date = Column(String, primary_key=False )
    visit_type = Column(String, primary_key=False )
    diagnosis = Column(String, primary_key=False )
    treatment = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    attachment_url = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Vaccinations(Base):
    __tablename__ = 'vaccinations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    pet_id = Column(Integer, primary_key=False )
    veterinarian_id = Column(Integer, primary_key=False )
    vaccine_name = Column(String, primary_key=False )
    vaccination_date = Column(Date, primary_key=False )
    next_due_date = Column(Date, primary_key=False )
    batch_number = Column(String, primary_key=False )
    dosage_ml = Column(Float, primary_key=False )
    notes = Column(String, primary_key=False )
    is_administered = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Appointments(Base):
    __tablename__ = 'appointments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    pet_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    veterinarian_id = Column(Integer, primary_key=False )
    appointment_time = Column(String, primary_key=False )
    reason = Column(String, primary_key=False )
    location = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    cancellation_reason = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Reminders(Base):
    __tablename__ = 'reminders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    pet_id = Column(Integer, primary_key=False )
    reminder_type = Column(String, primary_key=False )
    reminder_date = Column(String, primary_key=False )
    frequency = Column(String, primary_key=False )
    message = Column(String, primary_key=False )
    notification_method = Column(String, primary_key=False )
    is_recurring = Column(Integer, primary_key=False )
    is_completed = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


