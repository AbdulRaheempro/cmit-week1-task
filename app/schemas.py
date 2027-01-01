from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class IntakeItem(BaseModel):
    model_config = ConfigDict(
    extra="forbid",
    str_strip_whitespace=True,
)

    name: str = Field(min_length=1)
    email: EmailStr
    message: str = Field(min_length=5)

    @field_validator("name", "message")
    @classmethod
    def validate_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Field cannot be blank")
        return value.strip()


class IntakeResponse(BaseModel):
    request_id: str
    status: str
    total_received: int
    successful: int
    failed: int