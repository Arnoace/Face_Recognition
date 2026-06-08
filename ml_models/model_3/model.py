import cv2
import numpy as np
import torch
from facenet_pytorch import InceptionResnetV1
from ml_models.base_model import BaseFaceRecognitionModel

class Model3(BaseFaceRecognitionModel):
    def __init__(self):
        # 严格对应你的配置：model_3, 版本 1.0
        super().__init__(model_name="model_3", model_version="1.0")
        self.feature_dim = 512
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = None

    def load_model(self, model_path: str = None) -> bool:
        try:
            # 1. 初始阶段：直接加载公开的高质量预训练权重（vggface2）
            # 2. 训练阶段：当你自己训练完后，取消下面几行的注释，加载你自己的权重：
            # self.model = InceptionResnetV1(num_classes=你的总人数).to(self.device)
            # self.model.load_state_dict(torch.load(model_path, map_location=self.device))
            
            # 联调阶段先用这行（会自动下载现成的高手权重）：
            self.model = InceptionResnetV1(pretrained='vggface2').eval().to(self.device)
            return True
        except Exception as e:
            print(f"Model 3 加载失败: {e}")
            return False
    
    def preprocess(self, image: np.ndarray) -> torch.Tensor:
        """将前端传来的 OpenCV 图像 (H, W, C) 转化为模型需要的 Tensor"""
        # 转换 BGR 到 RGB，并缩放到 FaceNet 标准尺寸 160x160
        img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, (160, 160))
        # 归一化到 [-1, 1]
        img = (img - 127.5) / 128.0
        # 调整通道顺序从 (H, W, C) 到 (C, H, W)
        img = np.transpose(img, (2, 0, 1))
        return torch.tensor(img, dtype=torch.float32).unsqueeze(0).to(self.device)
    
    def extract_features(self, image: np.ndarray) -> np.ndarray:
        """提取 512 维特征向量"""
        with torch.no_grad():
            tensor_img = self.preprocess(image)
            # 提取特征并展平
            embedding = self.model(tensor_img).flatten().cpu().numpy()
            # L2 归一化（关键：这能让后续计算相似度变成简单的点积）
            return embedding / np.linalg.norm(embedding)
    
    def compute_similarity(self, feature1: np.ndarray, feature2: np.ndarray) -> float:
        """计算两个特征的相似度，返回 0 到 1 之间的得分"""
        dot_product = np.dot(feature1, feature2)
        # 将点积结果 [-1, 1] 映射到 [0, 1] 考勤打卡区间
        return float((dot_product + 1) / 2)

    def get_feature_dimension(self) -> int:
        return self.feature_dim
    
    
    # ml_models/model_3/model.py 的最后面

from ml_models.base_model import ModelRegistry
ModelRegistry.register("model_3", Model3)