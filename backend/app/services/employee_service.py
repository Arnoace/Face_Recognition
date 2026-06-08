"""
员工管理服务
"""

from sqlalchemy.orm import Session
from backend.app.models.db_models import Employee
from backend.app.utils.logger import setup_logger
from typing import List, Optional

logger = setup_logger(__name__)

class EmployeeService:
    """员工管理服务类"""
    
    @staticmethod
    def create_employee(db: Session, employee_id: str, name: str, 
                       department: str = None, email: str = None, 
                       phone: str = None) -> Employee:
        """创建员工"""
        try:
            employee = Employee(
                employee_id=employee_id,
                name=name,
                department=department,
                email=email,
                phone=phone,
                status="active"
            )
            db.add(employee)
            db.commit()
            db.refresh(employee)
            logger.info(f"员工创建成功: {employee_id}")
            return employee
        except Exception as e:
            db.rollback()
            logger.error(f"员工创建失败: {str(e)}")
            raise
    
    @staticmethod
    def get_employee(db: Session, employee_id: str) -> Optional[Employee]:
        """获取员工信息"""
        return db.query(Employee).filter(Employee.employee_id == employee_id).first()
    
    @staticmethod
    def get_all_employees(db: Session, status: str = "active") -> List[Employee]:
        """获取所有员工"""
        return db.query(Employee).filter(Employee.status == status).all()
    
    @staticmethod
    def update_employee(db: Session, employee_id: str, **kwargs) -> Optional[Employee]:
        """更新员工信息"""
        try:
            employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
            if employee:
                for key, value in kwargs.items():
                    if hasattr(employee, key):
                        setattr(employee, key, value)
                db.commit()
                db.refresh(employee)
                logger.info(f"员工信息更新成功: {employee_id}")
            return employee
        except Exception as e:
            db.rollback()
            logger.error(f"员工信息更新失败: {str(e)}")
            raise
    
    @staticmethod
    def delete_employee(db: Session, employee_id: str) -> bool:
        """删除员工（软删除，改状态）"""
        try:
            employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
            if employee:
                employee.status = "inactive"
                db.commit()
                logger.info(f"员工删除成功: {employee_id}")
                return True
            return False
        except Exception as e:
            db.rollback()
            logger.error(f"员工删除失败: {str(e)}")
            raise
