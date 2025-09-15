"""
日志工具
提供统一的日志管理功能
"""

import logging
import os
from datetime import datetime
from typing import Optional
from pathlib import Path


class Logger:
    """日志管理器"""
    
    def __init__(self, name: str = "dialogue_generation", 
                 log_file: Optional[str] = None,
                 level: str = "INFO"):
        """
        初始化日志管理器
        
        Args:
            name (str): 日志器名称
            log_file (str, optional): 日志文件路径
            level (str): 日志级别
        """
        self.name = name
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.upper()))
        
        # 避免重复添加处理器
        if not self.logger.handlers:
            self._setup_handlers(log_file)
    
    def _setup_handlers(self, log_file: Optional[str] = None) -> None:
        """设置日志处理器"""
        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 文件处理器
        if log_file:
            # 确保日志目录存在
            log_dir = os.path.dirname(log_file)
            if log_dir:
                os.makedirs(log_dir, exist_ok=True)
            
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(logging.DEBUG)
        
        # 设置格式
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        if log_file:
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
    
    def debug(self, message: str, **kwargs) -> None:
        """记录调试信息"""
        self.logger.debug(message, **kwargs)
    
    def info(self, message: str, **kwargs) -> None:
        """记录信息"""
        self.logger.info(message, **kwargs)
    
    def warning(self, message: str, **kwargs) -> None:
        """记录警告"""
        self.logger.warning(message, **kwargs)
    
    def error(self, message: str, **kwargs) -> None:
        """记录错误"""
        self.logger.error(message, **kwargs)
    
    def critical(self, message: str, **kwargs) -> None:
        """记录严重错误"""
        self.logger.critical(message, **kwargs)
    
    def exception(self, message: str, **kwargs) -> None:
        """记录异常信息（包含堆栈跟踪）"""
        self.logger.exception(message, **kwargs)
    
    def log_api_call(self, method: str, url: str, status_code: Optional[int] = None, 
                    response_time: Optional[float] = None) -> None:
        """
        记录 API 调用日志
        
        Args:
            method (str): HTTP 方法
            url (str): 请求 URL
            status_code (int, optional): 响应状态码
            response_time (float, optional): 响应时间（秒）
        """
        log_msg = f"API调用: {method} {url}"
        if status_code:
            log_msg += f" - 状态码: {status_code}"
        if response_time:
            log_msg += f" - 响应时间: {response_time:.3f}s"
        
        if status_code and status_code >= 400:
            self.error(log_msg)
        else:
            self.info(log_msg)
    
    def log_image_processing(self, operation: str, image_path: str, 
                           success: bool, details: Optional[str] = None) -> None:
        """
        记录图片处理日志
        
        Args:
            operation (str): 操作类型
            image_path (str): 图片路径
            success (bool): 是否成功
            details (str, optional): 详细信息
        """
        status = "成功" if success else "失败"
        log_msg = f"图片处理: {operation} {image_path} - {status}"
        if details:
            log_msg += f" - {details}"
        
        if success:
            self.info(log_msg)
        else:
            self.error(log_msg)
    
    def log_config_change(self, key: str, old_value: Any, new_value: Any) -> None:
        """
        记录配置变更日志
        
        Args:
            key (str): 配置键
            old_value (Any): 旧值
            new_value (Any): 新值
        """
        self.info(f"配置变更: {key} - {old_value} -> {new_value}")
    
    def set_level(self, level: str) -> None:
        """
        设置日志级别
        
        Args:
            level (str): 日志级别 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        self.logger.setLevel(getattr(logging, level.upper()))
    
    def add_file_handler(self, log_file: str, level: str = "DEBUG") -> None:
        """
        添加文件处理器
        
        Args:
            log_file (str): 日志文件路径
            level (str): 日志级别
        """
        # 确保日志目录存在
        log_dir = os.path.dirname(log_file)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(getattr(logging, level.upper()))
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
    
    def create_rotating_logger(self, log_file: str, max_bytes: int = 10*1024*1024, 
                             backup_count: int = 5) -> None:
        """
        创建轮转日志处理器
        
        Args:
            log_file (str): 日志文件路径
            max_bytes (int): 单个日志文件最大字节数
            backup_count (int): 保留的备份文件数量
        """
        from logging.handlers import RotatingFileHandler
        
        # 确保日志目录存在
        log_dir = os.path.dirname(log_file)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)
        
        rotating_handler = RotatingFileHandler(
            log_file, 
            maxBytes=max_bytes, 
            backupCount=backup_count,
            encoding='utf-8'
        )
        rotating_handler.setLevel(logging.DEBUG)
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        rotating_handler.setFormatter(formatter)
        
        self.logger.addHandler(rotating_handler)


# 创建全局日志器实例
default_logger = Logger()
