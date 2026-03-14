from typing import Optional
from pydantic import BaseModel, Field, field_validator, model_validator

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    country: str = "US"
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    
    def full_address(self) -> str:
        return f"{self.street}, {self.city}, {self.state}, {self.zip_code}"
    
class PropertyFeatures(BaseModel):
    bedrooms: Optional[float] = None