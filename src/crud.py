from sqlalchemy import select, delete, update
from src.database import engine, Base, new_session
from src.models import TaskModel
from src.schemas import TaskSchema, TaskCreateSchema, TaskPatchSchema


class CRUD:
    @classmethod
    async def setup_db(cls):
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)


    @classmethod
    async def create_task(cls, task_data: TaskCreateSchema) -> TaskSchema:
        """Создает в БД задачу"""
        async with new_session() as session:
            model = TaskModel(**task_data.model_dump())
            session.add(model)
            await session.flush()
            await session.commit()
            return TaskSchema.model_validate(model)


    @classmethod
    async def read_tasks(cls) -> list[TaskSchema]:
        """Получает все задачи из БД"""
        async with new_session() as session:
            result = await session.execute(select(TaskModel))
            return [TaskSchema.model_validate(task) for task in result.scalars().all()]


    @classmethod
    async def read_task_by_id(cls, task_id: int) -> TaskSchema:
        """Получает из БД задачу по id"""
        async with new_session() as session:
            result = await session.execute(select(TaskModel)
                                           .where(TaskModel.id == task_id))
            return TaskSchema.model_validate(result.scalar())


    @classmethod
    async def update_task_by_id(
            cls,
            task_id: int,
            task_data: TaskCreateSchema | TaskPatchSchema
    ) -> TaskSchema:
        """Обновляет в БД задачу (частично или полностью) по id"""
        async with new_session() as session:
            result = None
            if task_data.title is not None:
                result = await session.execute(update(TaskModel)
                                      .where(TaskModel.id == task_id)
                                      .values(title=task_data.title)
                                      .returning(TaskModel))
            if task_data.description is not None:
                result = await session.execute(update(TaskModel)
                                      .where(TaskModel.id == task_id)
                                      .values(description=task_data.description)
                                      .returning(TaskModel))
            if task_data.checked is not None:
                result = await session.execute(update(TaskModel)
                                      .where(TaskModel.id == task_id)
                                      .values(checked=task_data.checked)
                                      .returning(TaskModel))
            result = result.scalar() if result is not None else None
            await session.commit()
            return TaskSchema.model_validate(result)


    @classmethod
    async def delete_task_by_id(cls, task_id: int) -> None:
        """Удаляет в БД задачу по id"""
        async with new_session() as session:
            await session.execute(delete(TaskModel)
                                  .where(TaskModel.id == task_id))
            await session.commit()