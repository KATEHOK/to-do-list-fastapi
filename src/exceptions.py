import pydantic_core
from fastapi import HTTPException


class TaskNotFoundException(HTTPException):
    """http-исключение: задача не найдена"""
    def __init__(self, task_id: int):
        super().__init__(status_code=404, detail=f"Task (id={task_id}) not found")


PydanticValidationError = pydantic_core._pydantic_core.ValidationError
