"""cd
人脸识别考勤系统后端主入口
FastAPI 应用入口
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import sys
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.app.api import (
    employees_router,
    attendance_router,
    recognition_router,
    health_router,
    upload_router
)
from backend.app.services.db_service import init_db
from backend.app.utils.logger import setup_logger
from backend.app.utils.config_loader import load_config

# 设置日志
logger = setup_logger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="人脸识别考勤系统 API",
    description="基于人脸识别的员工考勤管理系统",
    version="1.0.0"
)

# CORS中间件配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发环境允许所有源，生产环境需要限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 加载配置
config = load_config()

# 路由前缀
API_PREFIX = config.get("backend", {}).get("api_prefix", "/api/v1")

# 注册路由
app.include_router(health_router.router, prefix=API_PREFIX, tags=["Health"])
app.include_router(employees_router.router, prefix=API_PREFIX, tags=["Employees"])
app.include_router(attendance_router.router, prefix=API_PREFIX, tags=["Attendance"])
app.include_router(recognition_router.router, prefix=API_PREFIX, tags=["Recognition"])
app.include_router(upload_router.router, prefix=API_PREFIX, tags=["Upload"])

# 挂载静态文件
static_dir = Path(__file__).parent.parent / "frontend" / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    logger.info(f"静态文件目录已挂载: {static_dir}")

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

# 应用启动事件
@app.on_event("startup")
async def startup_event():
    logger.info("系统启动中...")
    try:
        init_db()
        logger.info("数据库初始化完成")
    except Exception as e:
        logger.error(f"数据库初始化失败: {str(e)}")
        raise

# 应用关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("系统关闭")

# 根路由
@app.get("/")
async def root():
    return {
        "message": "欢迎使用人脸识别考勤系统 API",
        "version": "1.0.0",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }

if __name__ == "__main__":
    backend_config = config.get("backend", {})
    host = backend_config.get("host", "0.0.0.0")
    port = backend_config.get("port", 8000)
    debug = backend_config.get("debug", False)
    
    logger.info(f"启动服务器: {host}:{port}")
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )
