from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None


class ReadContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    scheduled_at: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    scheduled_at: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    scheduled_at: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    scheduled_at: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

