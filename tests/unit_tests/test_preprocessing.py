"""
单元测试 - 数据预处理模块
"""

import numpy as np
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from data_preprocessing import (
    FaceDetector,
    FaceAligner,
    ImageNormalizer,
    DataAugmentor
)

def test_face_detector():
    """测试人脸检测"""
    print("\n=== 测试人脸检测 ===")
    detector = FaceDetector()
    
    # 创建测试图像
    test_image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    try:
        faces = detector.detect_faces(test_image)
        print(f"✓ 检测到 {len(faces)} 个人脸")
    except Exception as e:
        print(f"✗ 检测失败: {str(e)}")

def test_face_aligner():
    """测试人脸对齐"""
    print("\n=== 测试人脸对齐 ===")
    aligner = FaceAligner()
    
    # 创建测试图像和关键点
    test_image = np.random.randint(0, 255, (200, 200, 3), dtype=np.uint8)
    landmarks = np.array([[50, 50], [150, 50], [100, 100]])
    
    try:
        aligned = aligner.align_face(test_image, landmarks)
        print(f"✓ 对齐成功，输出shape: {aligned.shape}")
    except Exception as e:
        print(f"✗ 对齐失败: {str(e)}")

def test_image_normalizer():
    """测试图像归一化"""
    print("\n=== 测试图像归一化 ===")
    normalizer = ImageNormalizer(target_size=(224, 224))
    
    # 创建测试图像
    test_image = np.random.randint(0, 255, (200, 200, 3), dtype=np.uint8)
    
    try:
        normalized = normalizer.normalize(test_image)
        print(f"✓ 归一化成功")
        print(f"  输出shape: {normalized.shape}")
        print(f"  像素值范围: [{normalized.min():.2f}, {normalized.max():.2f}]")
        
        standardized = normalizer.standardize(normalized)
        print(f"✓ 标准化成功")
        print(f"  均值: {standardized.mean():.4f}, 标准差: {standardized.std():.4f}")
    except Exception as e:
        print(f"✗ 归一化失败: {str(e)}")

def test_data_augmentor():
    """测试数据增强"""
    print("\n=== 测试数据增强 ===")
    augmentor = DataAugmentor()
    
    # 创建测试图像
    test_image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
    
    try:
        augmented = augmentor.augment(test_image)
        print(f"✓ 增强成功，输出shape: {augmented.shape}")
    except Exception as e:
        print(f"✗ 增强失败: {str(e)}")

def main():
    print("=" * 50)
    print("数据预处理模块单元测试")
    print("=" * 50)
    
    test_face_detector()
    test_face_aligner()
    test_image_normalizer()
    test_data_augmentor()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)

if __name__ == "__main__":
    main()
