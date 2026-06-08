"""
模型整合和系统测试
"""

import numpy as np
from ml_models.base_model import ModelRegistry

# ======= 模型 =======
from ml_models.model_3.model import Model3 
# =======================================================


class ModelEnsemble:
    """模型集合类 - 集成多个模型进行人脸识别"""
    
    def __init__(self):
        """初始化模型集合"""
        self.models = {}
        self._load_models()
    
    def _load_models(self):
        """加载所有注册的模型"""
        model_classes = ModelRegistry.get_all_models()
        for model_name, model_class in model_classes.items():
            try:
                self.models[model_name] = model_class()
                print(f"模型 {model_name} 加载成功")
            except Exception as e:
                print(f"模型 {model_name} 加载失败: {str(e)}")
    
    def recognize_with_single_model(self, image: np.ndarray, model_name: str, 
                                   reference_features: list) -> dict:
        """使用单个模型识别"""
        if model_name not in self.models:
            return {"error": f"模型 {model_name} 不存在"}
        
        model = self.models[model_name]
        success, confidence, info = model.recognize(image, reference_features)
        
        return {
            "model": model_name,
            "success": success,
            "confidence": confidence,
            "details": info
        }
    
    def recognize_with_ensemble(self, image: np.ndarray, reference_features_dict: dict) -> dict:
        """
        使用集合方法进行识别（多个模型投票）
        
        Args:
            image: 输入图像
            reference_features_dict: 每个模型的参考特征 {"model_1": [features], ...}
        
        Returns:
            集合识别结果
        """
        results = []
        confidences = []
        
        for model_name, reference_features in reference_features_dict.items():
            if model_name not in self.models:
                continue
            
            model = self.models[model_name]
            success, confidence, _ = model.recognize(image, reference_features)
            
            results.append(success)
            confidences.append(confidence)
        
        if not results:
            return {"error": "没有可用的模型"}
        
        # 投票决定最终结果
        final_success = sum(results) > len(results) / 2
        avg_confidence = np.mean(confidences)
        
        return {
            "success": final_success,
            "avg_confidence": avg_confidence,
            "individual_results": results,
            "individual_confidences": confidences
        }
    
    def list_available_models(self) -> list:
        """列出所有可用的模型"""
        return list(self.models.keys())

def test_model_ensemble():
    """测试模型集合"""
    print("\n========== 模型集合测试 ==========\n")
    
    ensemble = ModelEnsemble()
    
    print(f"可用模型: {ensemble.list_available_models()}\n")
    
    # 测试图像
    test_image = np.random.randn(224, 224, 3).astype(np.float32)
    
    # 参考特征
    reference_features = {
        "model_1": [np.random.randn(512).astype(np.float32)],
        "model_2": [np.random.randn(512).astype(np.float32)],
        "model_3": [np.random.randn(512).astype(np.float32)]
    }
    
    # 单个模型识别
    for model_name in ensemble.list_available_models():
        result = ensemble.recognize_with_single_model(
            test_image, 
            model_name,
            reference_features.get(model_name, [])
        )
        print(f"模型 {model_name} 结果:")
        print(f"  成功: {result['success']}")
        print(f"  置信度: {result['confidence']:.4f}\n")
    
    # 集合识别
    ensemble_result = ensemble.recognize_with_ensemble(test_image, reference_features)
    print("集合识别结果:")
    print(f"  最终成功: {ensemble_result['success']}")
    print(f"  平均置信度: {ensemble_result['avg_confidence']:.4f}")

if __name__ == "__main__":
    test_model_ensemble()
