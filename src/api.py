from fastapi import APIRouter, status
from src.crud import CRUD
from src.exceptions import TaskNotFoundException, PydanticValidationError
from src.schemas import TaskCreateSchema, TaskPatchSchema
from src.schemas import ResponseSchema, TaskResponseSchema, TasksResponseSchema


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/setup_db", summary="Create DB")
async def setup_db():
    """Настраивает БД"""
    await CRUD.setup_db()


@router.get("/hello", summary="Hello World!")
def hello() -> ResponseSchema:
    return ResponseSchema(msg="Hello World!")


@router.get("", summary="All tasks")
async def get_tasks() -> TasksResponseSchema:
    """Получение всех задач"""
    return TasksResponseSchema(tasks=await CRUD.read_tasks())


@router.get("/{task_id:int}", summary="Task info")
async def get_task(task_id: int) -> TaskResponseSchema:
    """Получение полной информации о задаче"""
    try:
        return TaskResponseSchema(task=await CRUD.read_task_by_id(task_id))
    except PydanticValidationError:
        raise TaskNotFoundException(task_id)


@router.delete("/{task_id:int}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete task")
async def delete_task(task_id: int):
    """Удаление задачи"""
    await CRUD.delete_task_by_id(task_id)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create new task")
async def post_task(data: TaskCreateSchema) -> TaskResponseSchema:
    """Создание задачи"""
    return TaskResponseSchema(task=await CRUD.create_task(data))


@router.put("/{task_id:int}", status_code=status.HTTP_200_OK, summary="Full task update")
async def update_task(task_id: int, data: TaskCreateSchema) -> TaskResponseSchema:
    """Полное обновление задачи"""
    try:
        return TaskResponseSchema(task=await CRUD.update_task_by_id(task_id, data))
    except PydanticValidationError:
        raise TaskNotFoundException(task_id)


@router.patch("/{task_id:int}", status_code=status.HTTP_200_OK, summary="Partial task update")
async def optional_update_task(task_id: int, data: TaskPatchSchema) -> TaskResponseSchema:
    """Частичное обновление задачи"""
    try:
        return TaskResponseSchema(task=await CRUD.update_task_by_id(task_id, data))
    except PydanticValidationError:
        raise TaskNotFoundException(task_id)
