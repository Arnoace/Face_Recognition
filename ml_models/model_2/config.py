"""
模型2的初始化和配置文件
"""

MODEL_NAME = "model_2"
MODEL_VERSION = "1.0"

# 模型特征维度
FEATURE_DIMENSION = 512

# 模型文件路径
MODEL_WEIGHTS_PATH = "./weights/model_2.pth"  # TODO: 修改为实际路径

# 输入图像尺寸
INPUT_SIZE = 112

# 识别阈值
RECOGNITION_THRESHOLD = 0.6

# 其他配置
CONFIG = {
    "model_name": MODEL_NAME,
    "version": MODEL_VERSION,
    "feature_dim": FEATURE_DIMENSION,
    "input_size": INPUT_SIZE,
    "threshold": RECOGNITION_THRESHOLD,
    # TODO: 添加你的模型特定配置
}
