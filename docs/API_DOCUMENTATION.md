# API 文档

## 基础信息

**API 版本**: v1  
**基础 URL**: `http://localhost:8000/api/v1`  
**认证**: (待实现)

## 健康检查

### GET /health
系统健康检查端点

**请求**: 无参数

**响应**:
```json
{
  "status": "healthy",
  "message": "系统运行正常",
  "database": "connected"
}
```

**状态码**: 200 成功, 500 系统异常

---

## 员工管理 API

### POST /employees
创建新员工

**请求体**:
```json
{
  "employee_id": "EMP001",
  "name": "张三",
  "department": "研发部",
  "email": "zhangsan@company.com",
  "phone": "13800138000"
}
```

**响应** (201 Created):
```json
{
  "id": 1,
  "employee_id": "EMP001",
  "name": "张三",
  "department": "研发部",
  "email": "zhangsan@company.com",
  "phone": "13800138000",
  "status": "active"
}
```

### GET /employees
获取所有员工

**请求**: 无参数

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "employee_id": "EMP001",
    "name": "张三",
    "department": "研发部",
    "email": "zhangsan@company.com",
    "phone": "13800138000",
    "status": "active"
  }
]
```

### GET /employees/{employee_id}
获取特定员工信息

**参数**:
- `employee_id` (string): 员工ID

**响应** (200 OK):
```json
{
  "id": 1,
  "employee_id": "EMP001",
  "name": "张三",
  "department": "研发部",
  "email": "zhangsan@company.com",
  "phone": "13800138000",
  "status": "active"
}
```

### PUT /employees/{employee_id}
更新员工信息

**参数**:
- `employee_id` (string): 员工ID

**请求体** (可选字段):
```json
{
  "name": "李四",
  "department": "运维部",
  "email": "lisi@company.com"
}
```

**响应** (200 OK): 更新后的员工信息

### DELETE /employees/{employee_id}
删除员工 (软删除)

**参数**:
- `employee_id` (string): 员工ID

**响应**: 204 No Content

---

## 考勤记录 API

### POST /attendance
创建考勤记录

**请求体**:
```json
{
  "employee_id": 1,
  "date": "2024-01-15",
  "check_in_time": "2024-01-15T08:30:00",
  "check_out_time": "2024-01-15T17:30:00",
  "status": "present",
  "recognition_confidence": 0.95,
  "model_used": "model_1"
}
```

**响应** (201 Created): 创建的考勤记录

### GET /attendance/employee/{employee_id}
获取员工的考勤记录

**参数**:
- `employee_id` (int): 员工数据库ID

**响应** (200 OK):
```json
[
  {
    "id": 1,
    "employee_id": 1,
    "date": "2024-01-15",
    "check_in_time": "2024-01-15T08:30:00",
    "check_out_time": "2024-01-15T17:30:00",
    "status": "present",
    "recognition_confidence": 0.95,
    "model_used": "model_1"
  }
]
```

### GET /attendance/date/{date}
获取特定日期的所有考勤记录

**参数**:
- `date` (string): 日期，格式 YYYY-MM-DD

**响应** (200 OK):
```json
{
  "date": "2024-01-15",
  "records": [...]
}
```

---

## 人脸识别 API

### POST /recognition/recognize
进行人脸识别

**请求** (multipart/form-data):
- `file` (file): 包含人脸的图像文件
- `employee_id` (string, optional): 员工ID (可选，用于单人识别)

**响应** (200 OK):
```json
{
  "success": true,
  "employee_id": "EMP001",
  "confidence": 0.95,
  "model_used": "model_1",
  "message": "识别成功"
}
```

### POST /recognition/register-face
注册员工人脸

**请求** (multipart/form-data):
- `employee_id` (string): 员工ID
- `file` (file): 人脸图像文件

**响应** (200 OK):
```json
{
  "success": true,
  "message": "人脸注册成功"
}
```

### GET /recognition/models
获取可用的识别模型列表

**请求**: 无参数

**响应** (200 OK):
```json
{
  "models": [
    {
      "name": "model_1",
      "status": "ready",
      "version": "1.0"
    },
    {
      "name": "model_2",
      "status": "ready",
      "version": "1.0"
    },
    {
      "name": "model_3",
      "status": "ready",
      "version": "1.0"
    }
  ]
}
```

---

## 错误响应格式

所有 API 错误响应采用以下格式:

```json
{
  "detail": "错误信息描述"
}
```

### 常见错误码

| 状态码 | 含义 | 示例 |
|--------|------|------|
| 400 | 请求参数错误 | 缺少必填字段 |
| 404 | 资源不存在 | 员工不存在 |
| 500 | 服务器错误 | 数据库连接失败 |

---

## 集成示例

### Python 客户端

```python
import requests

BASE_URL = "http://localhost:8000/api/v1"

# 创建员工
response = requests.post(
    f"{BASE_URL}/employees",
    json={
        "employee_id": "EMP001",
        "name": "张三",
        "department": "研发部"
    }
)
print(response.json())

# 进行人脸识别
with open("face.jpg", "rb") as f:
    response = requests.post(
        f"{BASE_URL}/recognition/recognize",
        files={"file": f},
        params={"employee_id": "EMP001"}
    )
print(response.json())
```

### JavaScript 客户端

```javascript
const BASE_URL = "http://localhost:8000/api/v1";

// 创建员工
fetch(`${BASE_URL}/employees`, {
  method: "POST",
  headers: {"Content-Type": "application/json"},
  body: JSON.stringify({
    employee_id: "EMP001",
    name: "张三",
    department: "研发部"
  })
})
.then(r => r.json())
.then(data => console.log(data));

// 进行人脸识别
const formData = new FormData();
formData.append("file", fileInput.files[0]);
formData.append("employee_id", "EMP001");

fetch(`${BASE_URL}/recognition/recognize`, {
  method: "POST",
  body: formData
})
.then(r => r.json())
.then(data => console.log(data));
```
