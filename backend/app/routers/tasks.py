"""
Router для управления задачами (CRUD).
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.database import get_db
from app.models import Task, User
from app.dependencies import get_current_user

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.get("", response_model=List[TaskResponse])
async def get_tasks(
    current_user: User = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Получение списка всех задач текущего пользователя.
    
    Returns:
        Список задач пользователя
    """
    tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
    return tasks


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    current_user: User = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Создание новой задачи.
    
    Args:
        task_data: Данные задачи (title)
        
    Returns:
        Созданная задача
    """
    task = Task(
        title=task_data.title,
        user_id=current_user.id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Обновление задачи.
    
    Args:
        task_id: ID задачи
        task_data: Данные для обновления (title, completed)
        
    Returns:
        Обновленная задача
        
    Raises:
        HTTPException: Если задача не найдена или не принадлежит пользователю
    """
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Задача не найдена"
        )
    
    # Обновление полей
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.completed is not None:
        task.completed = task_data.completed
    
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Удаление задачи.
    
    Args:
        task_id: ID задачи для удаления
        
    Raises:
        HTTPException: Если задача не найдена или не принадлежит пользователю
    """
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Задача не найдена"
        )
    
    db.delete(task)
    db.commit()
