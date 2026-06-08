"""
模型1的框架模板
成员1应基于此模板实现自己的人脸识别模型
"""

import numpy as np
from pathlib import Path
from ml_models.base_model import BaseFaceRecognitionModel, ModelRegistry

class Model1(BaseFaceRecognitionModel):
    """
    模型1 - [在此描述你的模型类型，如：ResNet50-based Face Recognition]
    
    TODO: 成员1 实现
    """
    
    def __init__(self):
        super().__init__(model_name="model_1", model_version="1.0")
        # TODO: 初始化你的模型参数
        self.feature_dim = 512  # 修改为你的模型特征维度
    
    def load_model(self, model_path: str) -> bool:
        """加载模型"""
        try:
            print(f"[Model1] 加载模型: {model_path}")
            # TODO: 实现模型加载逻辑
            # self.model = torch.load(model_path)
            self.is_loaded = True
            return True
        except Exception as e:
            print(f"[Model1] 模型加载失败: {str(e)}")
            return False
    
    def preprocess(self, image: np.ndarray) -> np.ndarray:
        """预处理图像"""
        # TODO: 实现你的预处理逻辑
        print(f"[Model1] 预处理图像: shape={image.shape}")
        return image
    
    def extract_features(self, image: np.ndarray) -> np.ndarray:
        """提取特征"""
        # TODO: 实现特征提取逻辑
        # 返回 shape 为 (feature_dim,) 的特征向量
        print(f"[Model1] 提取特征")
        return np.random.randn(self.feature_dim).astype(np.float32)
    
    def compute_similarity(self, feature1: np.ndarray, feature2: np.ndarray) -> float:
        """计算相似度"""
        # TODO: 实现相似度计算逻辑（通常为余弦相似度）
        similarity = np.dot(feature1, feature2) / (np.linalg.norm(feature1) * np.linalg.norm(feature2))
        return float((similarity + 1) / 2)  # 将[-1,1]映射到[0,1]
    
    def get_feature_dimension(self) -> int:
        """获取特征维度"""
        return self.feature_dim

# 注册模型
ModelRegistry.register("model_1", Model1)
