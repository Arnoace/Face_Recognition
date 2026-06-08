"""
人脸识别 API 路由
"""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from pydantic import BaseModel
from backend.app.services.db_service import get_db
from backend.app.utils.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter(prefix="/recognition", tags=["recognition"])

# Pydantic 模型
class RecognitionRequest(BaseModel):
    employee_id: str
    threshold: float = 0.6

class RecognitionResponse(BaseModel):
    success: bool
    employee_id: str
    confidence: float
    model_used: str
    message: str

@router.post("/recognize", response_model=RecognitionResponse)
async def recognize_face(file: UploadFile = File(...), 
                        employee_id: str = None,
                        db: Session = Depends(get_db)):
    """
    人脸识别端点
    接收图像文件，进行人脸识别，返回识别结果
    """
    if not file:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="未上传图像文件"
        )
    
    logger.info(f"人脸识别请求: 文件名={file.filename}, 员工ID={employee_id}")
    
    # 这里将调用实际的识别模型
    # TODO: 集成 model_1, model_2, model_3
    
    return {
        "success": False,
        "employee_id": employee_id,
        "confidence": 0.0,
        "model_used": "pending",
        "message": "模型集成中..."
    }

@router.post("/register-face")
async def register_face(employee_id: str, file: UploadFile = File(...),
                       db: Session = Depends(get_db)):
    """
    注册员工人脸
    采集并保存员工的人脸特征
    """
    if not file:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="未上传图像文件"
        )
    
    logger.info(f"人脸注册请求: 员工ID={employee_id}, 文件名={file.filename}")
    
    # TODO: 提取人脸特征并保存到数据库
    
    return {
        "success": False,
        "message": "功能开发中..."
    }

@router.get("/models")
async def get_available_models():
    """获取可用的识别模型列表"""
    return {
        "models": [
            {"name": "model_1", "status": "pending", "version": "1.0"},
            {"name": "model_2", "status": "pending", "version": "1.0"},
            {"name": "model_3", "status": "pending", "version": "1.0"}
        ]
    }
