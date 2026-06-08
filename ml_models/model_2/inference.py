"""
模型2的推理脚本框架
"""

import numpy as np
from model import Model2

def load_and_test():
    """加载模型并进行测试"""
    # TODO: 实现推理逻辑
    print("Model 2 inference started...")
    
    model = Model2()
    # model.load_model("./weights/model_2.pth")
    
    # 测试图像
    test_image = np.random.randn(112, 112, 3).astype(np.float32)
    
    # 提取特征
    features = model.extract_features(test_image)
    print(f"Features shape: {features.shape}")
    
    pass

if __name__ == "__main__":
    load_and_test()
