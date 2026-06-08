"""
人脸检测模块
"""

import cv2
import numpy as np
from typing import List, Tuple, Optional
from pathlib import Path

class FaceDetector:
    """人脸检测类"""
    
    def __init__(self, method: str = "mtcnn"):
        """
        初始化人脸检测器
        
        Args:
            method: 检测方法 ("mtcnn" 或 "retinaface")
        """
        self.method = method
        self.detector = None
    
    def detect_faces(self, image: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        检测图像中的人脸
        
        Args:
            image: 输入图像 (numpy array)
        
        Returns:
            人脸边界框列表 [(x, y, w, h), ...]
        """
        if image is None:
            raise ValueError("输入图像为None")
        
        # 这里将集成实际的检测算法
        # 临时返回空列表
        return []
    
    def crop_face(self, image: np.ndarray, bbox: Tuple[int, int, int, int]) -> np.ndarray:
        """
        从图像中裁剪人脸区域
        
        Args:
            image: 输入图像
            bbox: 人脸边界框 (x, y, w, h)
        
        Returns:
            裁剪后的人脸图像
        """
        x, y, w, h = bbox
        return image[y:y+h, x:x+w]
