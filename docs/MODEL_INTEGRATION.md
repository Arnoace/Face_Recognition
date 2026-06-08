# 模型集成指南

## 概述

本指南说明如何将您实现的人脸识别模型集成到系统中。系统采用统一的接口设计，使得三个不同的模型可以无缝集成。

## 模型集成流程

```
实现模型 → 遵循接口规范 → 注册到系统 → 测试 → 集成到 Ensemble
```

## 第一步: 实现基础模型类

所有模型必须继承 `BaseFaceRecognitionModel` 类并实现所有抽象方法。

### 模型位置
- Model 1: `ml_models/model_1/model.py`
- Model 2: `ml_models/model_2/model.py`
- Model 3: `ml_models/model_3/model.py`

### 必需实现的方法

```python
from ml_models.base_model import BaseFaceRecognitionModel

class YourModel(BaseFaceRecognitionModel):
    def __init__(self):
        super().__init__(model_name="model_X", model_version="1.0")
        self.feature_dim = 512  # 特征向量维度
    
    def load_model(self, model_path: str) -> bool:
        """
        加载模型权重
        
        Args:
            model_path: 模型文件路径
        
        Returns:
            是否加载成功
        """
        pass
    
    def preprocess(self, image: np.ndarray) -> np.ndarray:
        """
        预处理输入图像
        
        Args:
            image: 原始图像 (numpy array, shape: (H, W, 3))
        
        Returns:
            预处理后的图像
        """
        pass
    
    def extract_features(self, image: np.ndarray) -> np.ndarray:
        """
        提取特征向量
        
        Args:
            image: 预处理后的图像
        
        Returns:
            特征向量 (shape: (feature_dim,), dtype: float32)
        """
        pass
    
    def compute_similarity(self, feature1: np.ndarray, 
                          feature2: np.ndarray) -> float:
        """
        计算两个特征向量的相似度
        
        Args:
            feature1: 特征向量1 (shape: (feature_dim,))
            feature2: 特征向量2 (shape: (feature_dim,))
        
        Returns:
            相似度分数 (范围: 0-1)
        """
        pass
    
    def get_feature_dimension(self) -> int:
        """返回特征向量的维度"""
        pass
```

## 第二步: 配置模型参数

编辑对应的 `config.py` 文件:

```python
# ml_models/model_X/config.py

MODEL_NAME = "model_X"
MODEL_VERSION = "1.0"
FEATURE_DIMENSION = 512  # 特征维度
MODEL_WEIGHTS_PATH = "./weights/model_X.pth"  # 权重文件路径
INPUT_SIZE = 224  # 输入图像尺寸
RECOGNITION_THRESHOLD = 0.6  # 识别阈值

CONFIG = {
    "model_name": MODEL_NAME,
    "version": MODEL_VERSION,
    "feature_dim": FEATURE_DIMENSION,
    "input_size": INPUT_SIZE,
    "threshold": RECOGNITION_THRESHOLD,
    # 其他模型特定配置
}
```

## 第三步: 设置依赖包

编辑对应的 `requirements.txt`:

```
# ml_models/model_X/requirements.txt
numpy==1.24.3
torch==2.1.0  # 或 tensorflow==2.14.0
scikit-learn==1.3.2
# 其他所需的依赖包
```

## 第四步: 测试单个模型

使用 `inference.py` 脚本进行单模型测试:

```bash
cd ml_models/model_X
python inference.py
```

## 第五步: 模型注册

模型会通过代码自动注册:

```python
# ml_models/model_X/model.py 的末尾

# 注册模型到系统
ModelRegistry.register("model_X", YourModel)
```

## 第六步: 集成测试

运行集成测试以验证模型是否正确集成:

```bash
# 从项目根目录运行
python tests/integration_tests/test_model_ensemble.py
```

## 最佳实践

### 1. 特征维度一致性
所有三个模型的特征维度应保持一致(建议都为512维)，以便系统集成

### 2. 相似度范围
相似度计算结果必须在 [0, 1] 范围内
- 0: 完全不相同
- 1: 完全相同
- 0.5: 中等相似

### 3. 错误处理
在所有方法中添加异常处理:

```python
def extract_features(self, image):
    try:
        # 模型推理代码
        features = self.model(image)
        return features
    except Exception as e:
        raise RuntimeError(f"特征提取失败: {str(e)}")
```

### 4. 性能优化
- 使用 GPU 进行推理 (如可用)
- 推理时间控制在 < 1 秒
- 支持批处理 (可选)

### 5. 日志记录
使用系统的日志模块进行调试:

```python
from backend.app.utils.logger import setup_logger

logger = setup_logger(__name__)
logger.info(f"模型 {self.model_name} 加载成功")
```

## 集成到后端 API

模型集成到后端后，可通过 REST API 使用:

### 获取模型列表
```bash
curl http://localhost:8000/api/v1/recognition/models
```

### 进行人脸识别
```bash
curl -X POST http://localhost:8000/api/v1/recognition/recognize \
  -F "file=@face.jpg" \
  -F "employee_id=EMP001"
```

## 模型 Ensemble 使用

系统会自动将三个模型组成 Ensemble:

```python
from tests.integration_tests.test_model_ensemble import ModelEnsemble

ensemble = ModelEnsemble()

# 单个模型识别
result = ensemble.recognize_with_single_model(
    image, "model_1", reference_features
)

# 集合识别 (投票)
result = ensemble.recognize_with_ensemble(
    image, reference_features_dict
)
```

## 常见问题

### Q: 特征维度必须是512吗?
A: 不一定，但系统配置假设都是512。如需不同维度，请修改系统配置。

### Q: 如何优化推理速度?
A: 
1. 使用 GPU 加速
2. 模型量化 (INT8/FP16)
3. 模型剪枝
4. ONNX 转换

### Q: 如何处理不同的输入大小?
A: 在 `preprocess()` 方法中进行图像缩放到统一大小

### Q: 可以使用预训练模型吗?
A: 完全支持，在 `load_model()` 中加载预训练权重

## 性能基准

### 预期性能指标
| 指标 | 目标 |
|------|------|
| 推理时间 | < 1 秒 |
| 识别准确率 | > 95% |
| 特征提取时间 | < 100ms |

## 版本控制

记录你的模型版本:

```python
MODEL_VERSION = "1.0"  # 初始版本
MODEL_VERSION = "1.1"  # 改进版本
MODEL_VERSION = "2.0"  # 主要更新
```

## 支持和反馈

- 遇到问题请先查看 [FAQ](./FAQ.md)
- 提交 Issue 到项目代码库
- 联系技术负责人
