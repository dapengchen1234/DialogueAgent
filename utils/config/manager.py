"""
配置管理工具
提供统一的配置管理功能
"""

import json
import os
from typing import Dict, Any, Optional
from pathlib import Path


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_file: str = "config.json"):
        """
        初始化配置管理器
        
        Args:
            config_file (str): 配置文件路径
        """
        self.config_file = config_file
        self.config = {}
        self.load_config()
    
    def load_config(self) -> None:
        """加载配置文件"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            else:
                # 创建默认配置
                self.create_default_config()
        except Exception as e:
            print(f"加载配置文件失败: {e}")
            self.config = {}
    
    def save_config(self) -> bool:
        """
        保存配置到文件
        
        Returns:
            bool: 保存是否成功
        """
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"保存配置文件失败: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值
        
        Args:
            key (str): 配置键，支持点号分隔的嵌套键 (如 'api.key')
            default (Any): 默认值
            
        Returns:
            Any: 配置值
        """
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any) -> None:
        """
        设置配置值
        
        Args:
            key (str): 配置键，支持点号分隔的嵌套键
            value (Any): 配置值
        """
        keys = key.split('.')
        config = self.config
        
        # 创建嵌套字典结构
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        # 设置最终值
        config[keys[-1]] = value
    
    def update(self, updates: Dict[str, Any]) -> None:
        """
        批量更新配置
        
        Args:
            updates (Dict[str, Any]): 要更新的配置字典
        """
        for key, value in updates.items():
            self.set(key, value)
    
    def delete(self, key: str) -> bool:
        """
        删除配置项
        
        Args:
            key (str): 配置键
            
        Returns:
            bool: 删除是否成功
        """
        keys = key.split('.')
        config = self.config
        
        try:
            for k in keys[:-1]:
                config = config[k]
            del config[keys[-1]]
            return True
        except (KeyError, TypeError):
            return False
    
    def create_default_config(self) -> None:
        """创建默认配置"""
        self.config = {
            "api": {
                "key": "sk-Wtc9rhVlIe31vofcDHYDVYScR22ePQtPPivoTEBKYCpXJ1XU",
                "base_url": "https://yunwu.ai/v1/chat/completions",
                "model": "gemini-2.5-pro",
                "timeout": 30
            },
            "image": {
                "max_size": [1024, 1024],
                "supported_formats": ["jpg", "jpeg", "png", "webp"],
                "quality": 85
            },
            "logging": {
                "level": "INFO",
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                "file": "logs/app.log"
            },
            "cache": {
                "enabled": True,
                "ttl": 3600,
                "max_size": 100
            }
        }
        self.save_config()
    
    def get_api_config(self) -> Dict[str, Any]:
        """获取 API 相关配置"""
        return self.get('api', {})
    
    def get_image_config(self) -> Dict[str, Any]:
        """获取图片处理相关配置"""
        return self.get('image', {})
    
    def get_logging_config(self) -> Dict[str, Any]:
        """获取日志相关配置"""
        return self.get('logging', {})
    
    def get_cache_config(self) -> Dict[str, Any]:
        """获取缓存相关配置"""
        return self.get('cache', {})
    
    def validate_config(self) -> bool:
        """
        验证配置的完整性
        
        Returns:
            bool: 配置是否有效
        """
        required_keys = [
            'api.key',
            'api.base_url',
            'api.model'
        ]
        
        for key in required_keys:
            if self.get(key) is None:
                print(f"缺少必需的配置项: {key}")
                return False
        
        return True
    
    def export_config(self, file_path: str) -> bool:
        """
        导出配置到指定文件
        
        Args:
            file_path (str): 导出文件路径
            
        Returns:
            bool: 导出是否成功
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"导出配置失败: {e}")
            return False
    
    def import_config(self, file_path: str) -> bool:
        """
        从指定文件导入配置
        
        Args:
            file_path (str): 导入文件路径
            
        Returns:
            bool: 导入是否成功
        """
        try:
            if not os.path.exists(file_path):
                print(f"配置文件不存在: {file_path}")
                return False
                
            with open(file_path, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
            
            self.config.update(imported_config)
            return True
        except Exception as e:
            print(f"导入配置失败: {e}")
            return False
