"""
API 客户端工具
提供统一的 API 调用接口
"""

import requests
import json
from typing import Optional, List, Dict, Any


class APIClient:
    """统一的 API 客户端类"""
    
    def __init__(self, api_key: str, base_url: str, model: str = "gemini-2.5-pro"):
        """
        初始化 API 客户端
        
        Args:
            api_key (str): API 密钥
            base_url (str): API 基础 URL
            model (str): 默认模型名称
        """
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
    
    def call_chat_api(self, messages: List[Dict[str, Any]], 
                     stream: bool = True, 
                     model: Optional[str] = None) -> Optional[str]:
        """
        调用聊天 API
        
        Args:
            messages (List[Dict]): 消息列表
            stream (bool): 是否使用流式响应
            model (str, optional): 模型名称，默认使用初始化时的模型
            
        Returns:
            str: 完整的响应内容（非流式）或 None（流式）
        """
        payload = json.dumps({
            "model": model or self.model,
            "messages": messages,
            "stream": stream
        })
        
        try:
            response = requests.request("POST", self.base_url, 
                                      headers=self.headers, 
                                      data=payload, 
                                      stream=stream)
            response.raise_for_status()
            
            if stream:
                self._handle_stream_response(response)
                return None
            else:
                return self._handle_non_stream_response(response)
                
        except requests.exceptions.RequestException as e:
            print(f"API调用失败: {e}")
            return None
    
    def _handle_stream_response(self, response: requests.Response) -> None:
        """处理流式响应"""
        print("流式响应:")
        for line in response.iter_lines():
            if line:
                line = line.decode('utf-8')
                if line.startswith('data: '):
                    if line == 'data: [DONE]':
                        break
                    try:
                        data = json.loads(line[6:])
                        if 'choices' in data and len(data['choices']) > 0:
                            delta = data['choices'][0].get('delta', {})
                            if 'content' in delta:
                                print(delta['content'], end='', flush=True)
                    except json.JSONDecodeError:
                        continue
        print()
    
    def _handle_non_stream_response(self, response: requests.Response) -> Optional[str]:
        """处理非流式响应"""
        try:
            data = response.json()
            if 'choices' in data and len(data['choices']) > 0:
                return data['choices'][0]['message']['content']
            return None
        except json.JSONDecodeError:
            print("响应解析失败")
            return None
    
    def build_text_message(self, text: str, role: str = "user") -> Dict[str, Any]:
        """
        构建纯文本消息
        
        Args:
            text (str): 文本内容
            role (str): 角色，默认为 "user"
            
        Returns:
            Dict: 消息字典
        """
        return {
            "role": role,
            "content": text
        }
    
    def build_multimodal_message(self, text: str, image_data: str, 
                               role: str = "user") -> Dict[str, Any]:
        """
        构建多模态消息（文本+图片）
        
        Args:
            text (str): 文本内容
            image_data (str): base64 编码的图片数据
            role (str): 角色，默认为 "user"
            
        Returns:
            Dict: 消息字典
        """
        content = [
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{image_data}"
                }
            },
            {
                "type": "text",
                "text": text
            }
        ]
        
        return {
            "role": role,
            "content": content
        }
