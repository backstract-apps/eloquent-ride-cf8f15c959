from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DndGhostTable(BaseModel):
    person_name: Optional[str]=None
    person_role: Optional[str]=None
    company_name: Optional[str]=None
    company_email: Optional[str]=None
    role_hired_for: Optional[str]=None
    city: Optional[str]=None
    industry: Optional[str]=None
    estimated_cost: Optional[str]=None
    days_lost: Optional[str]=None
    process_breakdown: Optional[str]=None
    timeline_files: Optional[Dict]=None


class ReadDndGhostTable(BaseModel):
    person_name: Optional[str]=None
    person_role: Optional[str]=None
    company_name: Optional[str]=None
    company_email: Optional[str]=None
    role_hired_for: Optional[str]=None
    city: Optional[str]=None
    industry: Optional[str]=None
    estimated_cost: Optional[str]=None
    days_lost: Optional[str]=None
    process_breakdown: Optional[str]=None
    timeline_files: Optional[Dict]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthMagicLink(BaseModel):
    email: Optional[str]=None
    token_hash: Optional[str]=None
    is_used: Optional[bool]=None
    expires_at: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuthMagicLink(BaseModel):
    email: Optional[str]=None
    token_hash: Optional[str]=None
    is_used: Optional[bool]=None
    expires_at: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class NotionUsers(BaseModel):
    email: Optional[str]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadNotionUsers(BaseModel):
    email: Optional[str]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[datetime.time]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV1Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV1UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV2Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV2UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV3Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV3UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV4Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV4UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV5Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV5UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV8Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV9Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV6Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV6UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV7Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV7UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV8UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV9UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV10Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV10UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV11Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV11UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV12Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV12UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV13Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV13UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostV14Users(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutV14UsersUserId(BaseModel):
    user_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    notion_user_id: Optional[str]=None
    notion_access_token: Optional[str]=None
    notion_workspace_id: Optional[str]=None
    notion_workspace_name: Optional[str]=None
    notion_workspace_icon: Optional[str]=None
    notion_connected_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV1UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v1_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV1UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v1_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV2UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v2_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV2UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v2_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV3UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v3_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV3UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v3_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV4UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v4_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV4UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v4_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV5UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v5_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV5UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v5_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV10UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v10_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV8UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v8_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV9UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v9_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV6UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v6_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV6UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v6_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV7UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v7_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV7UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v7_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV8UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v8_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV9UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v9_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV10UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v10_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV11UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v11_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV11UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v11_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV12UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v12_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV12UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v12_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV13UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v13_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV13UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v13_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetV14UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_v14_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteV14UsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_v14_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
