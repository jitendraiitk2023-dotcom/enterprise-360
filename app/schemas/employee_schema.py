from pydantic import BaseModel, Field, ConfigDict


class EmployeeCreate(BaseModel):
    """Schema used to create a new employee."""

    employee_id: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Unique employee ID"
    )

    full_name: str = Field(
        ...,
        min_length=2,
        max_length=150,
        description="Employee full name"
    )

    department: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Employee department"
    )

    designation: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Employee job designation"
    )

    skills: list[str] = Field(
        default_factory=list,
        description="Employee skills"
    )


class EmployeeUpdate(BaseModel):
    """Schema used for partial employee updates."""

    full_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    department: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    designation: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    skills: list[str] | None = None


class EmployeeResponse(BaseModel):
    """Schema returned to API clients."""

    model_config = ConfigDict(from_attributes=True)

    employee_id: str
    full_name: str
    department: str
    designation: str
    skills: list[str]