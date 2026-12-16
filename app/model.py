from pydantic import BaseModel, Field

class Employee(BaseModel):
    """
    Representation an employee 360 plateform"""

    employee_id: str=Field(
        ...,
        min_length=1,
        description="Unique Employee indentification number"
    )

    full_name: str=Field(
        ...,
        min_length=2,
        description="Full name of the employee"
    )

    department: str=Field(
        ...,
        min_length=1,
        description="Department in which the employee works"

    )

    designation:str=Field(
        ...,
        min_length=1,
        description="Employee's job designation"
    )

    skills:list[str]=Field(
        default_factory=list,
        description="Technical and professional skills"
    )

