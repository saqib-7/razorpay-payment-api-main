from pydantic import BaseModel, EmailStr
from datetime import datetime

class PaymentCreate(BaseModel):
    amount: float
    currency: str = "INR"
    customer_name: str | None = None
    customer_email: EmailStr | None = None
    customer_phone: str | None = None
    description: str | None = None

class PaymentResponse(BaseModel):
    id: int
    payment_id: str
    order_id: str
    amount: float
    currency: str
    status: str
    customer_email: str | None = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class OrderCreateResponse(BaseModel):
    order_id: str
    amount: float
    currency: str
    key_id: str
    customer_name: str | None = None
    customer_email: str | None = None

class WebhookPayload(BaseModel):
    event: str
    payload: dict

class RefundCreate(BaseModel):
    payment_id: str
    amount: float | None = None  
    notes: dict | None = None

class RefundResponse(BaseModel):
    refund_id: str
    payment_id: str
    amount: float
    status: str
    speed: str
    created_at: int