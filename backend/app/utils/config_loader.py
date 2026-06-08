"""
配置文件加载器
"""

import yaml
from pathlib import Path
from typing import Dict, Any

def load_config() -> Dict[str, Any]:
    """
    加载配置文件
    
    Returns:
        Dict[str, Any]: 配置字典
    """
    config_path = Path(__file__).parent.parent.parent.parent / "config" / "config.yaml"
    
    if not config_path.exists():
        raise FileNotFoundError(f"配置文件未找到: {config_path}")
    
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    return config if config else {}

def get_model_config(model_name: str) -> Dict[str, Any]:
    """
    获取特定模型的配置
    
    Args:
        model_name: 模型名称 (model_1, model_2, model_3)
    
    Returns:
        Dict[str, Any]: 模型配置字典
    """
    config = load_config()
    models_config = config.get("models", {})
    return models_config.get(model_name, {})
