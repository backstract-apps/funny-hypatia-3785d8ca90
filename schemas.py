from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str
    employee_id: Optional[Union[int, float]]=None
    changes_summary: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str
    employee_id: Optional[Union[int, float]]=None
    changes_summary: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    employee_name: str
    mobile_number: str
    designation: str
    office: str
    pen_number: str
    seat_number: Optional[str]=None
    eoffice_id: Optional[str]=None
    punching_id: Optional[str]=None
    birth_date_dt: Any
    date_of_entry_in_service_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEmployees(BaseModel):
    employee_name: str
    mobile_number: str
    designation: str
    office: str
    pen_number: str
    seat_number: Optional[str]=None
    eoffice_id: Optional[str]=None
    punching_id: Optional[str]=None
    birth_date_dt: Any
    date_of_entry_in_service_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action: str = Field(..., max_length=50)
    employee_id: Optional[Union[int, float]]=None
    changes_summary: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    action: str = Field(..., max_length=50)
    employee_id: Optional[Union[int, float]]=None
    changes_summary: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    employee_name: str = Field(..., max_length=255)
    mobile_number: str = Field(..., max_length=20)
    designation: str = Field(..., max_length=100)
    office: str = Field(..., max_length=100)
    pen_number: str = Field(..., max_length=50)
    seat_number: Optional[str]=None
    eoffice_id: Optional[str]=None
    punching_id: Optional[str]=None
    birth_date_dt: str = Field(..., max_length=100)
    date_of_entry_in_service_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: str = Field(..., max_length=100)
    employee_name: str = Field(..., max_length=255)
    mobile_number: str = Field(..., max_length=20)
    designation: str = Field(..., max_length=100)
    office: str = Field(..., max_length=100)
    pen_number: str = Field(..., max_length=50)
    seat_number: Optional[str]=None
    eoffice_id: Optional[str]=None
    punching_id: Optional[str]=None
    birth_date_dt: str = Field(..., max_length=100)
    date_of_entry_in_service_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
