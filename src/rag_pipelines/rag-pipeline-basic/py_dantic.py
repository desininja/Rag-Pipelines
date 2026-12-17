from typing_extensions import Self
from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator, model_validator

class UserSignup(BaseModel):
    # 1. Built-in constraints using Field()
    username: str = Field(min_length=3, max_length=20)
    age: int = Field(ge=18, le=120)  # ge = greater than or equal to 18

    # 2. Built-in specialized type for email validation
    email: EmailStr

    password: str = Field(min_length=8)
    confirm_password: str

    # 3. Custom single-field validator
    @field_validator("username")
    @classmethod
    def check_username(cls, value: str) -> str:
        if " " in value:
            raise ValueError("Username cannot contain spaces")
        return value.lower()  # You can also clean/transform the data

    # 4. Cross-field validator (checks multiple fields together)
    @model_validator(mode="after")
    def check_passwords_match(self) -> Self:
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

# --- Test with INVALID data ---
bad_signup = {
    "username": "Al ice",         # Fails custom validator (has a space)
    "age": 15,                    # Fails Field(ge=18)
    "email": "not-an-email",      # Fails EmailStr
    "password": "secretpassword",
    "confirm_password": "differentpassword"  # Fails model_validator
}

try:
    user = UserSignup(**bad_signup)
except ValidationError as e:
    print(e)