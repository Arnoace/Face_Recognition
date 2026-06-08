"""
上传路由 - 处理员工图片上传
"""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
import shutil
from pathlib import Path
from backend.app.services.db_service import get_db
from backend.app.utils.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter(prefix="/upload", tags=["upload"])

# 创建员工图片保存目录
UPLOAD_DIR = Path(__file__).parent.parent.parent / "datasets" / "employee_images"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/employee-image")
async def upload_employee_image(
    employee_id: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    上传员工头像图片
    
    Args:
        employee_id: 员工ID
        file: 图片文件
    
    Returns:
        上传结果
    """
    try:
        if not file:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="未上传文件"
            )
        
        # 创建员工目录
        employee_dir = UPLOAD_DIR / employee_id
        employee_dir.mkdir(parents=True, exist_ok=True)
        
        # 保存文件
        file_path = employee_dir / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"员工图片上传成功: {employee_id} - {file.filename}")
        
        return {
            "success": True,
            "message": "图片上传成功",
            "employee_id": employee_id,
            "filename": file.filename,
            "file_path": str(file_path)
        }
    
    except Exception as e:
        logger.error(f"员工图片上传失败: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"上传失败: {str(e)}"
        )

@router.post("/register-employee")
async def register_employee(
    employee_id: str = Form(...),
    name: str = Form(...),
    department: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    注册新员工（包括上传头像）
    """
    try:
        from backend.app.services.employee_service import EmployeeService
        
        # 检查员工是否已存在
        existing = EmployeeService.get_employee(db, employee_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"员工 {employee_id} 已存在"
            )
        
        # 创建员工
        employee = EmployeeService.create_employee(
            db,
            employee_id=employee_id,
            name=name,
            department=department
        )
        
        # 保存员工图片
        employee_dir = UPLOAD_DIR / employee_id
        employee_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = employee_dir / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"员工注册成功: {employee_id}")
        
        return {
            "success": True,
            "message": "员工注册成功",
            "employee": {
                "id": employee.id,
                "employee_id": employee.employee_id,
                "name": employee.name,
                "department": employee.department
            },
            "image_file": str(file_path)
        }
    
    except Exception as e:
        logger.error(f"员工注册失败: {str(e)}")
        if isinstance(e, HTTPException):
            raise
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"注册失败: {str(e)}"
        )
