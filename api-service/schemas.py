from pydantic import BaseModel, field_validator
from datetime import datetime


# ================================
# 🟢 CREATE MODEL
# ================================
class TransactionCreate(BaseModel):
    id: str
    user_id: str
    amount: float
    category: str
    status: str

    # ✅ user_id validation
    @field_validator("user_id")
    @classmethod
    def validate_user_id(cls, v):
        if not v or v.strip() == "":
            raise ValueError("user_id cannot be empty")
        return v

    # ✅ amount validation
    @field_validator("amount")
    @classmethod
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError("amount must be greater than 0")
        return v

    # ✅ category validation
    @field_validator("category")
    @classmethod
    def validate_category(cls, v):
        if not v or v.strip() == "":
            raise ValueError("category cannot be empty")
        return v

    # ✅ status validation
    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        allowed = ["success", "failed"]
        if v.lower() not in allowed:
            raise ValueError("status must be 'success' or 'failed'")
        return v.lower()


# ================================
# 🟢 RESPONSE MODEL
# ================================
class TransactionResponse(BaseModel):
    id: str
    user_id: str
    amount: float
    category: str
    timestamp: datetime
    status: str

    class Config:
        from_attributes = True