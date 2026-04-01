from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# BASE
class UserBase(BaseModel):
    name: str
    email: EmailStr

# CREATE
class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=72)  

# UPDATE
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(default=None, min_length=8, max_length=72)

# RESPONSE
class UserResponse(UserBase):
    id: int

    model_config = {"from_attributes": True}  