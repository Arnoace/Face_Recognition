"""
模型3的推理脚本框架
"""

import numpy as np
from model import Model3

def load_and_test():
    """加载模型并进行测试"""
    # TODO: 实现推理逻辑
    print("Model 3 inference started...")
    
    model = Model3()
    # model.load_model("./weights/model_3.pth")
    
    # 测试图像
    test_image = np.random.randn(160, 160, 3).astype(np.float32)
    
    # 提取特征
    features = model.extract_features(test_image)
    print(f"Features shape: {features.shape}")
    
    pass

if __name__ == "__main__":
    load_and_test()
