"""
健康检查路由
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.services.db_service import get_db
from backend.app.utils.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter()

@router.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """
    系统健康检查
    """
    try:
        # 测试数据库连接
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "message": "系统运行正常",
            "database": "connected"
        }
    except Exception as e:
        logger.error(f"健康检查失败: {str(e)}")
        return {
            "status": "unhealthy",
            "message": "系统异常",
            "error": str(e),
            "database": "disconnected"
        }

@router.get("/status")
async def status():
    """获取系统状态"""
    return {
        "status": "running",
        "version": "1.0.0",
        "service": "Face Recognition Attendance System"
    }
