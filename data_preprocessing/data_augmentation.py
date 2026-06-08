"""
数据增强模块
"""

import cv2
import numpy as np
from typing import Optional

class DataAugmentor:
    """数据增强类"""
    
    def __init__(self, random_flip: bool = True, random_rotation: float = 10,
                 random_brightness: float = 0.2):
        """
        初始化数据增强器
        
        Args:
            random_flip: 是否随机翻转
            random_rotation: 随机旋转角度范围
            random_brightness: 随机亮度调整范围
        """
        self.random_flip = random_flip
        self.random_rotation = random_rotation
        self.random_brightness = random_brightness
    
    def augment(self, image: np.ndarray) -> np.ndarray:
        """
        应用数据增强
        
        Args:
            image: 输入图像
        
        Returns:
            增强后的图像
        """
        if image is None:
            raise ValueError("输入图像为None")
        
        # 随机翻转
        if self.random_flip and np.random.rand() > 0.5:
            image = cv2.flip(image, 1)
        
        # 随机旋转
        if self.random_rotation > 0:
            angle = np.random.uniform(-self.random_rotation, self.random_rotation)
            h, w = image.shape[:2]
            matrix = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
            image = cv2.warpAffine(image, matrix, (w, h))
        
        # 随机亮度调整
        if self.random_brightness > 0:
            brightness = np.random.uniform(-self.random_brightness, self.random_brightness)
            image = cv2.convertScaleAbs(image, alpha=1.0 + brightness, beta=0)
        
        return image
