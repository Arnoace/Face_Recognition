"""
API 模块初始化 - 导入所有路由
"""

from . import health_router
from . import employees_router
from . import attendance_router
from . import recognition_router
from . import upload_router

__all__ = [
    'health_router',
    'employees_router',
    'attendance_router',
    'recognition_router',
    'upload_router'
]
