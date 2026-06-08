"""
单元测试 - 后端 API 测试
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health_check():
    """测试健康检查"""
    print("\n=== 测试健康检查 ===")
    response = client.get("/api/v1/health")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print(f"✓ 健康检查成功: {response.json()}")
    else:
        print(f"✗ 健康检查失败")

def test_status():
    """测试状态端点"""
    print("\n=== 测试状态端点 ===")
    response = client.get("/api/v1/status")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print(f"✓ 获取状态成功: {response.json()}")
    else:
        print(f"✗ 获取状态失败")

def test_get_available_models():
    """测试获取可用模型"""
    print("\n=== 测试获取可用模型 ===")
    response = client.get("/api/v1/recognition/models")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✓ 获取模型列表成功:")
        for model in data.get("models", []):
            print(f"  - {model['name']}: {model['status']}")
    else:
        print(f"✗ 获取模型列表失败")

def main():
    print("=" * 50)
    print("后端 API 单元测试")
    print("=" * 50)
    
    test_health_check()
    test_status()
    test_get_available_models()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)

if __name__ == "__main__":
    main()
