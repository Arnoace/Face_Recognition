"""
图像归一化模块
"""

import cv2
import numpy as np
from typing import Tuple

class ImageNormalizer:
    """图像归一化类"""
    
    def __init__(self, target_size: Tuple[int, int] = (224, 224)):
        """
        初始化归一化器
        
        Args:
            target_size: 目标图像大小
        """
        self.target_size = target_size
    
    def normalize(self, image: np.ndarray) -> np.ndarray:
        """
        归一化图像
        
        Args:
            image: 输入图像
        
        Returns:
            归一化后的图像
        """
        if image is None:
            raise ValueError("输入图像为None")
        
        # 调整大小
        image = cv2.resize(image, self.target_size)
        
        # 归一化像素值到 [0, 1]
        image = image.astype(np.float32) / 255.0
        
        return image
    
    def standardize(self, image: np.ndarray) -> np.ndarray:
        """
        标准化图像 (mean=0, std=1)
        
        Args:
            image: 输入图像
        
        Returns:
            标准化后的图像
        """
        # 计算均值和标准差
        mean = np.mean(image, axis=(0, 1))
        std = np.std(image, axis=(0, 1))
        
        # 避免除以0
        std[std == 0] = 1
        
        # 标准化
        return (image - mean) / std
