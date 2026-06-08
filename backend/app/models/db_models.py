"""
数据库模型定义
使用 SQLAlchemy ORM 定义数据库表结构
"""

from sqlalchemy import Column, Integer, String, DateTime, Float, Text, ForeignKey, Boolean, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
from pathlib import Path

Base = declarative_base()

class Employee(Base):
    """员工表"""
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    department = Column(String(100))
    email = Column(String(100))
    phone = Column(String(20))
    status = Column(String(20), default="active")  # active, inactive, leave
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    attendance_records = relationship("AttendanceRecord", back_populates="employee")
    face_features = relationship("FaceFeature", back_populates="employee")


class AttendanceRecord(Base):
    """考勤记录表"""
    __tablename__ = "attendance_records"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False, index=True)
    check_in_time = Column(DateTime)
    check_out_time = Column(DateTime)
    date = Column(String(10), index=True)  # YYYY-MM-DD
    status = Column(String(20))  # present, absent, late, early_leave
    recognition_confidence = Column(Float)  # 识别置信度
    model_used = Column(String(20))  # model_1, model_2, model_3
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    employee = relationship("Employee", back_populates="attendance_records")


class FaceFeature(Base):
    """人脸特征表 - 存储预提取的人脸特征向量"""
    __tablename__ = "face_features"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False, index=True)
    feature_vector = Column(Text)  # JSON格式存储特征向量
    model_name = Column(String(20), nullable=False)  # model_1, model_2, model_3
    feature_dim = Column(Integer)  # 特征维度
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    employee = relationship("Employee", back_populates="face_features")


class ModelPerformance(Base):
    """模型性能评分表"""
    __tablename__ = "model_performance"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    model_name = Column(String(20), nullable=False)  # model_1, model_2, model_3
    accuracy = Column(Float)  # 准确率
    precision = Column(Float)  # 精准率
    recall = Column(Float)  # 召回率
    f1_score = Column(Float)  # F1 分数
    inference_time = Column(Float)  # 平均推理时间（毫秒）
    test_date = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text)  # 备注
    created_at = Column(DateTime, default=datetime.utcnow)


def get_db_url():
    """获取数据库URL"""
    db_path = Path(__file__).parent.parent.parent / "database" / "attendance.db"
    db_path.parent.mkdir(exist_ok=True)
    return f"sqlite:///{db_path}"


def create_tables():
    """创建所有数据库表"""
    engine = create_engine(get_db_url())
    Base.metadata.create_all(engine)
    return engine
