"""
快速启动指南
"""

# ============================================================
# 人脸识别考勤系统 - 快速启动指南
# ============================================================

## 环境要求
# - Python 3.8+
# - Node.js 14+ (前端)
# - pip/conda (Python 包管理)
# - Git

## 第一步: 克隆项目并安装依赖

# 1. 进入项目目录
cd Face_Recognition

# 2. 创建虚拟环境
python -m venv .venv

# 3. 激活虚拟环境 (Windows)
.venv\Scripts\activate
# 或 (Linux/Mac)
source .venv/bin/activate

# 4. 安装 Python 依赖
pip install -r config/requirements.txt

# 5. 安装前端依赖 (可选)
cd frontend
npm install
cd ..

## 第二步: 配置系统

# 编辑配置文件
# config/config.yaml - 系统配置
# config/requirements.txt - Python 依赖

## 第三步: 启动后端服务

cd backend
python main.py

# 服务会在 http://localhost:8000 启动
# API 文档在 http://localhost:8000/docs

## 第四步: 启动前端应用 (可选)

cd frontend
npm start

# 前端应用会在 http://localhost:3000 启动

## 第五步: 开发你的模型

# 成员1: 进入 ml_models/model_1 目录
cd ml_models/model_1
python train.py  # 训练模型
python inference.py  # 测试模型

# 成员2: 进入 ml_models/model_2 目录
cd ml_models/model_2
python train.py  # 训练模型
python inference.py  # 测试模型

# 成员3: 进入 ml_models/model_3 目录
cd ml_models/model_3
python train.py  # 训练模型
python inference.py  # 测试模型

## 第六步: 运行测试

# 单元测试
python tests/unit_tests/test_preprocessing.py
python tests/unit_tests/test_api.py

# 集成测试
python tests/integration_tests/test_model_ensemble.py

## 常用命令

# 查看 API 文档
# http://localhost:8000/docs (Swagger UI)
# http://localhost:8000/redoc (ReDoc)

# 健康检查
curl http://localhost:8000/api/v1/health

# 获取模型列表
curl http://localhost:8000/api/v1/recognition/models

# 创建员工
curl -X POST http://localhost:8000/api/v1/employees \
  -H "Content-Type: application/json" \
  -d '{"employee_id":"EMP001","name":"张三","department":"研发部"}'

## 项目结构

Face_Recognition/
├── frontend/                # 前端应用
├── backend/                 # 后端服务
├── ml_models/              # ML 模型
│   ├── model_1/            # 成员1的模型
│   ├── model_2/            # 成员2的模型
│   └── model_3/            # 成员3的模型
├── data_preprocessing/     # 数据预处理
├── datasets/               # 数据集
├── tests/                  # 测试
├── docs/                   # 文档
├── config/                 # 配置
├── logs/                   # 日志
└── README.md              # 项目说明

## 文档

- [系统架构](./docs/ARCHITECTURE.md)
- [API 文档](./docs/API_DOCUMENTATION.md)
- [模型集成指南](./docs/MODEL_INTEGRATION.md)

## 故障排除

### 问题: 后端无法启动
解决: 检查是否安装了所有依赖包
pip install -r config/requirements.txt

### 问题: 数据库错误
解决: 数据库会自动创建，检查 database/ 目录权限

### 问题: 模型加载失败
解决: 检查模型权重文件路径是否正确

## 常见问题

Q: 模型之间是否会相互冲突?
A: 不会，每个模型在独立的目录中，可以独立开发

Q: 如何集成自己的模型?
A: 参考 docs/MODEL_INTEGRATION.md

Q: 如何修改系统配置?
A: 编辑 config/config.yaml 文件

Q: 如何添加新的考勤时间?
A: 编辑 config/config.yaml 中的 attendance 部分

## 支持

有任何问题，请查看相关文档或联系项目负责人
