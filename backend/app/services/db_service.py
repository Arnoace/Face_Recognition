"""
数据库服务层
处理数据库操作和会话管理
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from pathlib import Path
from backend.app.models.db_models import Base, create_tables, get_db_url
from backend.app.utils.logger import setup_logger

logger = setup_logger(__name__)

# 数据库引擎
_engine = None
SessionLocal = None

def init_db():
    """初始化数据库"""
    global _engine, SessionLocal
    
    db_url = get_db_url()
    logger.info(f"数据库路径: {db_url}")
    
    try:
        _engine = create_engine(
            db_url,
            connect_args={"check_same_thread": False},
            poolclass=StaticPool
        )
        
        # 创建所有表
        Base.metadata.create_all(_engine)
        logger.info("数据库表创建成功")
        
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)
        logger.info("数据库会话工厂创建成功")
        
    except Exception as e:
        logger.error(f"数据库初始化失败: {str(e)}")
        raise

def get_session() -> Session:
    """获取数据库会话"""
    if SessionLocal is None:
        raise RuntimeError("数据库未初始化，请先调用 init_db()")
    return SessionLocal()

def close_session(session: Session):
    """关闭数据库会话"""
    if session:
        session.close()

def get_db():
    """FastAPI 依赖注入 - 获取数据库会话"""
    db = get_session()
    try:
        yield db
    finally:
        close_session(db)
