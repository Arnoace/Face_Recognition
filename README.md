# 人脸识别考勤系统

一个基于深度学习的人脸识别考勤管理系统，支持多个人脸识别算法模型的集成。

## 项目结构

```
Face_Recognition/
├── frontend/                    # 前端应用
│   ├── public/
│   ├── src/
│   └── package.json
├── backend/                     # 后端服务
│   ├── app/
│   │   ├── api/                # API 路由
│   │   ├── models/             # 数据库模型
│   │   ├── services/           # 业务逻辑服务
│   │   └── utils/              # 工具函数
│   ├── config/                 # 配置文件
│   └── main.py
├── ml_models/                  # 机器学习模型
│   ├── model_1/               # 模型1（分配给成员1）
│   ├── model_2/               # 模型2（分配给成员2）
│   └── model_3/               # 模型3（分配给成员3）
├── data_preprocessing/         # 数据预处理模块
│   ├── face_detection.py       # 人脸检测
│   ├── face_alignment.py       # 人脸对齐
│   ├── normalization.py        # 图像归一化
│   └── data_augmentation.py    # 数据增强
├── datasets/                   # 数据集
│   ├── raw_data/              # 原始采集数据
│   ├── preprocessed_data/     # 预处理后的数据
│   └── test_set/              # 测试集
├── database/                   # 数据库
│   ├── attendance.db
│   └── schema.sql
├── tests/                      # 测试
│   ├── unit_tests/            # 单元测试
│   └── integration_tests/      # 集成测试
├── docs/                       # 文档
│   ├── API_DOCUMENTATION.md
│   ├── ARCHITECTURE.md
│   └── MODEL_INTEGRATION.md
└── config/                     # 配置
    ├── config.yaml
    └── requirements.txt
```

## 核心模块说明

### 1. 前端模块 (frontend/)
- 员工照片采集界面
- 考勤记录查询
- 系统管理界面

### 2. 后端模块 (backend/)
- FastAPI 或 Flask 服务
- 员工信息管理
- 考勤记录管理
- 模型推理接口

### 3. 数据预处理 (data_preprocessing/)
- 人脸检测
- 人脸对齐
- 图像归一化
- 数据增强

### 4. ML 模型 (ml_models/)
每个模型文件夹包含：
- model_training.py - 模型训练脚本
- model_inference.py - 模型推理脚本
- model_weights/ - 模型权重
- requirements.txt - 依赖包

### 5. 数据集 (datasets/)
- raw_data/ - 原始采集的员工照片
- preprocessed_data/ - 预处理后的数据
- test_set/ - 测试数据集

## 安装与运行

### 环境设置
```bash
# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 安装依赖
pip install -r config/requirements.txt
```

### 运行后端
```bash
cd backend
python main.py
```

### 运行前端
```bash
cd frontend
npm install
npm start
```

## 模型集成说明

每个模型独立开发，但需要遵循统一的接口规范：

### 模型接口规范
```python
class FaceRecognitionModel:
    def preprocess(self, image):
        """图像预处理"""
        pass
    
    def extract_features(self, image):
        """提取特征向量"""
        pass
    
    def recognize(self, image, threshold=0.6):
        """人脸识别"""
        pass
    
    def get_model_info(self):
        """返回模型信息"""
        pass
```

## 数据库架构

### 主要表结构
- employees: 员工表
- attendance_records: 考勤记录表
- face_features: 人脸特征表
- model_performance: 模型性能评分表

## 工作分工

| 成员 | 负责模块 | 任务 |
|------|--------|------|
| 成员1 | model_1 | 人脸识别模型1的开发与训练 |
| 成员2 | model_2 | 人脸识别模型2的开发与训练 |
| 成员3 | model_3 | 人脸识别模型3的开发与训练 |
| 整体 | 其他 | 框架集成、测试、部署 |

## API 文档

见 [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)

## 体系架构

见 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## 模型集成指南

见 [docs/MODEL_INTEGRATION.md](docs/MODEL_INTEGRATION.md)

## 许可证

MIT

