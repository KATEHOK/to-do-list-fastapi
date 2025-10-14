from pydantic import BaseModel, Field, ConfigDict


# Request schemas

class StrictRequestSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

class TaskCreateSchema(StrictRequestSchema):
    title: str = Field(max_length=16)
    description: str = Field(max_length=64)
    checked: bool = Field(default=False)

class TaskPatchSchema(StrictRequestSchema):
    title: str | None = Field(max_length=16, default=None)
    description: str | None = Field(max_length=64, default=None)
    checked: bool | None = Field(default=None)


#  General schemas

class TaskSchema(TaskCreateSchema):
    id: int
    class Config:
        from_attributes = True


# Response schemas

class ResponseSchema(BaseModel):
    msg: str | None = Field(default=None)
    model_config = ConfigDict(extra="forbid")

class TaskResponseSchema(ResponseSchema):
    task: TaskSchema

class TasksResponseSchema(ResponseSchema):
    tasks: list[TaskSchema]