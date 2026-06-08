# 模型1 (Model 1)

成员1负责的人脸识别模型实现

## 快速开始

### 1. 环境设置
```bash
cd ml_models/model_1
pip install -r requirements.txt
```

### 2. 配置模型
编辑 `config.py` 文件，设置你的模型参数

### 3. 实现模型
在 `model.py` 中实现 `Model1` 类的所有抽象方法：
- `load_model()`: 加载模型权重
- `preprocess()`: 图像预处理
- `extract_features()`: 特征提取
- `compute_similarity()`: 相似度计算
- `get_feature_dimension()`: 特征维度

### 4. 训练模型
```bash
python train.py
```

### 5. 测试推理
```bash
python inference.py
```

## 文件结构
```
model_1/
├── model.py              # 模型实现（TODO）
├── config.py             # 模型配置
├── train.py              # 训练脚本框架
├── inference.py          # 推理脚本框架
├── weights/              # 模型权重目录（需创建）
│   └── model_1.pth      # 模型权重文件
├── requirements.txt      # Python依赖
└── README.md            # 本文档
```

## 接口规范

所有模型必须继承 `BaseFaceRecognitionModel` 并实现以下方法：

```python
class Model1(BaseFaceRecognitionModel):
    def load_model(self, model_path: str) -> bool:
        """加载模型权重"""
        pass
    
    def preprocess(self, image: np.ndarray) -> np.ndarray:
        """预处理图像"""
        pass
    
    def extract_features(self, image: np.ndarray) -> np.ndarray:
        """提取特征向量"""
        pass
    
    def compute_similarity(self, feature1: np.ndarray, feature2: np.ndarray) -> float:
        """计算相似度"""
        pass
    
    def get_feature_dimension(self) -> int:
        """返回特征维度"""
        pass
```

## 注意事项

1. **特征维度一致性**: 所有模型都应输出相同维度的特征向量（推荐512维）
2. **相似度范围**: 相似度分数应在[0, 1]范围内
3. **模型注册**: 实现完成后，模型会自动通过 `ModelRegistry` 注册
4. **测试**: 在集成到系统前，请充分测试你的模型

## 常见问题

### Q: 如何加载预训练的模型？
A: 在 `load_model()` 方法中实现你的模型加载逻辑，支持PyTorch、TensorFlow等框架

### Q: 特征维度可以不同吗？
A: 虽然理论上可以不同，但建议保持一致以便系统集成。如需不同维度，请在系统配置中声明

### Q: 如何调试模型？
A: 在虚拟环境中运行 `python inference.py` 进行单独测试

## 支持

有任何问题或建议，请联系项目组
