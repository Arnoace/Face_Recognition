"""
员工管理 API 路由
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from backend.app.services.db_service import get_db
from backend.app.services.employee_service import EmployeeService
from backend.app.utils.logger import setup_logger
from typing import List

logger = setup_logger(__name__)

router = APIRouter(prefix="/employees", tags=["employees"])

# Pydantic 模型
class EmployeeCreate(BaseModel):
    employee_id: str
    name: str
    department: str = None
    email: str = None
    phone: str = None

class EmployeeUpdate(BaseModel):
    name: str = None
    department: str = None
    email: str = None
    phone: str = None
    status: str = None

class EmployeeResponse(BaseModel):
    id: int
    employee_id: str
    name: str
    department: str
    email: str
    phone: str
    status: str
    
    class Config:
        from_attributes = True

@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
async def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    """创建新员工"""
    # 检查员工是否已存在
    existing = EmployeeService.get_employee(db, employee.employee_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"员工 {employee.employee_id} 已存在"
        )
    
    return EmployeeService.create_employee(
        db,
        employee_id=employee.employee_id,
        name=employee.name,
        department=employee.department,
        email=employee.email,
        phone=employee.phone
    )

@router.get("/{employee_id}", response_model=EmployeeResponse)
async def get_employee(employee_id: str, db: Session = Depends(get_db)):
    """获取员工信息"""
    employee = EmployeeService.get_employee(db, employee_id)
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"员工 {employee_id} 不存在"
        )
    return employee

@router.get("/", response_model=List[EmployeeResponse])
async def get_all_employees(db: Session = Depends(get_db)):
    """获取所有员工"""
    return EmployeeService.get_all_employees(db)

@router.put("/{employee_id}", response_model=EmployeeResponse)
async def update_employee(employee_id: str, employee: EmployeeUpdate, 
                         db: Session = Depends(get_db)):
    """更新员工信息"""
    existing = EmployeeService.get_employee(db, employee_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"员工 {employee_id} 不存在"
        )
    
    update_data = employee.dict(exclude_unset=True)
    return EmployeeService.update_employee(db, employee_id, **update_data)

@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee(employee_id: str, db: Session = Depends(get_db)):
    """删除员工"""
    success = EmployeeService.delete_employee(db, employee_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"员工 {employee_id} 不存在"
        )
