#!/usr/bin/env python3
"""
测试 logger 功能
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
sys.path.append(str(Path(__file__).parent))

from utils import Logger, ConfigManager

def test_logger():
    """测试 logger 功能"""
    print("=== 测试 Logger ===")
    
    # 测试1: 基本 logger
    logger1 = Logger("TestLogger")
    logger1.info("这是一条信息日志")
    logger1.warning("这是一条警告日志")
    logger1.error("这是一条错误日志")
    
    # 测试2: 带文件输出的 logger
    logger2 = Logger("FileLogger", "logs/test.log", "DEBUG")
    logger2.debug("这是调试信息")
    logger2.info("这是文件日志信息")
    logger2.error("这是文件错误日志")
    
    # 测试3: 使用配置的 logger
    config = ConfigManager()
    logger_config = config.get_logging_config()
    logger3 = Logger("ConfigLogger", logger_config.get("file"), logger_config.get("level"))
    logger3.info("使用配置的日志器")
    
    # 测试4: 特殊日志方法
    logger3.log_api_call("GET", "https://api.example.com", 200, 1.5)
    logger3.log_image_processing("resize", "test.jpg", True, "调整到 512x512")
    logger3.log_config_change("test.key", "old_value", "new_value")
    
    print("=== Logger 测试完成 ===")

if __name__ == "__main__":
    test_logger()
