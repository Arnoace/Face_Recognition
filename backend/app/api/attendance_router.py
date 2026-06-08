"""
考勤记录 API 路由
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from backend.app.services.db_service import get_db
from backend.app.utils.logger import setup_logger
from typing import List

logger = setup_logger(__name__)

router = APIRouter(prefix="/attendance", tags=["attendance"])

# Pydantic 模型
class AttendanceRecordCreate(BaseModel):
    employee_id: int
    date: str
    check_in_time: datetime = None
    check_out_time: datetime = None
    status: str
    recognition_confidence: float = None
    model_used: str = None

class AttendanceRecordResponse(BaseModel):
    id: int
    employee_id: int
    date: str
    check_in_time: datetime
    check_out_time: datetime
    status: str
    recognition_confidence: float
    model_used: str
    
    class Config:
        from_attributes = True

@router.post("/", response_model=AttendanceRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_attendance_record(record: AttendanceRecordCreate, 
                                   db: Session = Depends(get_db)):
    """创建考勤记录"""
    logger.info(f"创建考勤记录: 员工ID={record.employee_id}, 日期={record.date}")
    return {"message": "考勤记录创建成功"}

@router.get("/employee/{employee_id}", response_model=List[AttendanceRecordResponse])
async def get_employee_attendance(employee_id: int, db: Session = Depends(get_db)):
    """获取员工的考勤记录"""
    logger.info(f"获取员工考勤记录: 员工ID={employee_id}")
    return []

@router.get("/date/{date}")
async def get_attendance_by_date(date: str, db: Session = Depends(get_db)):
    """获取特定日期的所有考勤记录"""
    logger.info(f"获取日期考勤记录: {date}")
    return {"date": date, "records": []}
