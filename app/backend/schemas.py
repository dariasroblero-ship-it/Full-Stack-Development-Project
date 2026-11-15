from pydantic import BaseModel, ConfigDict, Field

class DriverBase(BaseModel):
    name: str = Field(min_length=1, description="The driver's name.")
    age: int = Field(gt=0, description="The driver's age.")
    team: str = Field(min_length=1, description="The driver's team.")
    country: str = Field(min_length=1, description="The driver's country.")
    image_url: str = Field(min_length=1, description="The driver's image URL.")

class DriverCreate(DriverBase):
    """Schema for creating a driver."""

class DriverUpdate(DriverBase):
    """Schema for updating a driver."""

class DriverResponse(DriverBase):
    id: int
    model_config = ConfigDict(from_attributes=True)