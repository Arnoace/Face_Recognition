"""
人脸识别模型的基类和接口定义
所有模型都应继承此基类并实现所有抽象方法
"""

from abc import ABC, abstractmethod
import numpy as np
from typing import Tuple, Dict, Any, Optional
from pathlib import Path

class BaseFaceRecognitionModel(ABC):
    """人脸识别模型基类"""
    
    def __init__(self, model_name: str, model_version: str = "1.0"):
        """
        初始化模型
        
        Args:
            model_name: 模型名称 (model_1, model_2, model_3)
            model_version: 模型版本
        """
        self.model_name = model_name
        self.model_version = model_version
        self.model = None
        self.is_loaded = False
    
    @abstractmethod
    def load_model(self, model_path: str) -> bool:
        """
        加载模型权重
        
        Args:
            model_path: 模型权重文件路径
        
        Returns:
            bool: 是否加载成功
        """
        pass
    
    @abstractmethod
    def preprocess(self, image: np.ndarray) -> np.ndarray:
        """
        预处理图像
        
        Args:
            image: 输入图像 (numpy array)
        
        Returns:
            预处理后的图像
        """
        pass
    
    @abstractmethod
    def extract_features(self, image: np.ndarray) -> np.ndarray:
        """
        从图像中提取特征向量
        
        Args:
            image: 输入图像 (预处理后)
        
        Returns:
            特征向量 (1D numpy array)
        """
        pass
    
    @abstractmethod
    def compute_similarity(self, feature1: np.ndarray, feature2: np.ndarray) -> float:
        """
        计算两个特征向量的相似度
        
        Args:
            feature1: 特征向量1
            feature2: 特征向量2
        
        Returns:
            相似度分数 (0-1)
        """
        pass
    
    def recognize(self, image: np.ndarray, reference_features: list, 
                 threshold: float = 0.6) -> Tuple[bool, float, Dict[str, Any]]:
        """
        识别人脸
        
        Args:
            image: 输入图像
            reference_features: 参考特征向量列表
            threshold: 识别阈值
        
        Returns:
            (是否识别成功, 置信度, 详细信息字典)
        """
        try:
            # 预处理
            processed_image = self.preprocess(image)
            
            # 提取特征
            features = self.extract_features(processed_image)
            
            if not reference_features:
                return False, 0.0, {"error": "参考特征为空"}
            
            # 计算相似度
            similarities = []
            for ref_feature in reference_features:
                similarity = self.compute_similarity(features, ref_feature)
                similarities.append(similarity)
            
            # 找到最高相似度
            max_similarity = max(similarities)
            
            # 判断是否识别成功
            success = max_similarity >= threshold
            
            return success, max_similarity, {
                "similarities": similarities,
                "max_similarity": max_similarity,
                "threshold": threshold
            }
        except Exception as e:
            return False, 0.0, {"error": str(e)}
    
    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
        return {
            "name": self.model_name,
            "version": self.model_version,
            "is_loaded": self.is_loaded,
            "feature_dimension": self.get_feature_dimension()
        }
    
    @abstractmethod
    def get_feature_dimension(self) -> int:
        """
        获取特征向量的维度
        
        Returns:
            特征维度
        """
        pass

class ModelRegistry:
    """模型注册表 - 管理所有可用的模型"""
    
    _models = {}
    
    @classmethod
    def register(cls, model_name: str, model_class):
        """注册模型"""
        cls._models[model_name] = model_class
    
    @classmethod
    def get_model(cls, model_name: str) -> Optional[BaseFaceRecognitionModel]:
        """获取模型"""
        return cls._models.get(model_name)
    
    @classmethod
    def get_all_models(cls) -> Dict[str, type]:
        """获取所有注册的模型"""
        return cls._models.copy()
    
    @classmethod
    def list_models(cls) -> list:
        """列出所有模型名称"""
        return list(cls._models.keys())
