import sys
import os
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))
from utils import APIClient, ImageProcessor, ConfigManager, Logger


class BasicAgent:
    def __init__(self, config_file="config.json"):
        """
        初始化基础代理类
        
        Args:
            config_file (str): 配置文件路径
        """
        # 加载配置
        self.config = ConfigManager(config_file)
        
        # 获取 API 配置
        api_config = self.config.get_api_config()
        
        # 创建 API 客户端
        self.api_client = APIClient(
            api_key=api_config["key"],
            base_url=api_config["base_url"],
            model=api_config["model"]
        )
        
        # 创建日志器
        logger_config = self.config.get_logging_config()
        self.logger = Logger("BasicAgent", logger_config.get("file"), logger_config.get("level"))
        
        self.logger.info("BasicAgent 初始化完成")
    
    def call_api(self, text=None, image_path=None, messages=None, stream=False):
        """
        调用API接口
        
        Args:
            text (str): 文本输入
            image_path (str): 图片文件路径（可选）
            messages (list): 直接传入的消息列表（可选）
            stream (bool): 是否使用流式响应
            
        Returns:
            str: 完整的响应内容（非流式）或 None（流式）
        """
        try:
            # 构建消息内容
            if messages is not None:
                # 如果直接传入了messages，使用它
                api_messages = messages
            else:
                # 根据text和image_path构建消息
                if image_path and text:
                    # 多模态消息（图片+文本）
                    image_data = ImageProcessor.encode_image_to_base64(image_path)
                    if image_data:
                        message = self.api_client.build_multimodal_message(text, image_data)
                        api_messages = [message]
                        self.logger.log_image_processing("encode", image_path, True)
                    else:
                        self.logger.error(f"图片编码失败: {image_path}")
                        return None
                elif text:
                    # 纯文本消息
                    message = self.api_client.build_text_message(text)
                    api_messages = [message]
                else:
                    self.logger.error("必须提供 text 或 messages 参数")
                    return None
            
            # 调用 API
            self.logger.info(f"调用API - 流式: {stream}")
            response = self.api_client.call_chat_api(api_messages, stream=stream)
            
            # 记录 API 调用
            self.logger.log_api_call("POST", self.api_client.base_url)
            
            return response
                
        except Exception as e:
            self.logger.error(f"API调用失败: {e}")
            return None
    
    def update_config(self, key, value):
        """
        更新配置
        
        Args:
            key (str): 配置键
            value (Any): 配置值
        """
        old_value = self.config.get(key)
        self.config.set(key, value)
        self.config.save_config()
        self.logger.log_config_change(key, old_value, value)
    
    def get_config(self, key, default=None):
        """
        获取配置值
        
        Args:
            key (str): 配置键
            default (Any): 默认值
            
        Returns:
            Any: 配置值
        """
        return self.config.get(key, default)


# 使用示例
if __name__ == "__main__":
    # 创建代理实例
    agent = BasicAgent()
    
    # # 示例1: 纯文本输入
    # print("=== 纯文本示例 ===")
    # result = agent.call_api(text="你好", stream=False)
    # print(result)

    # #示例2: 图片+文本输入
    # print("\n=== 图片+文本示例 ===")
    # result = agent.call_api(text="请描述这张图片", image_path="demo_data/P7.png", stream=False)
    # print(result)
    
    # 示例3: 直接传入消息列表（保持向后兼容）
    print("\n=== 消息列表示例 ===")
    messages = [
        {
            "role": "user",
            "content": "写一个小情书"
        }
    ]
    agent.call_api(messages=messages, stream=True)
    
    # # 示例4: 配置管理
    # print("\n=== 配置管理示例 ===")
    # agent.update_config("api.timeout", 60)
    # timeout = agent.get_config("api.timeout")
    # print(f"API超时设置: {timeout}秒")