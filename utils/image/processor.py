"""
图片处理工具
提供图片编码、解码、格式转换等功能
"""

import base64
import os
from typing import Optional, Tuple
from PIL import Image
import io


class ImageProcessor:
    """图片处理工具类"""
    
    @staticmethod
    def encode_image_to_base64(image_path: str) -> Optional[str]:
        """
        将图片文件编码为 base64 字符串
        
        Args:
            image_path (str): 图片文件路径
            
        Returns:
            str: base64 编码的图片数据，失败返回 None
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片文件不存在: {image_path}")
                return None
                
            with open(image_path, "rb") as image_file:
                image_data = base64.b64encode(image_file.read()).decode('utf-8')
                return image_data
        except Exception as e:
            print(f"图片编码失败: {e}")
            return None
    
    @staticmethod
    def decode_base64_to_image(base64_data: str) -> Optional[Image.Image]:
        """
        将 base64 字符串解码为 PIL Image 对象
        
        Args:
            base64_data (str): base64 编码的图片数据
            
        Returns:
            Image.Image: PIL Image 对象，失败返回 None
        """
        try:
            image_data = base64.b64decode(base64_data)
            image = Image.open(io.BytesIO(image_data))
            return image
        except Exception as e:
            print(f"图片解码失败: {e}")
            return None
    
    @staticmethod
    def resize_image(image_path: str, max_size: Tuple[int, int] = (1024, 1024), 
                    output_path: Optional[str] = None) -> Optional[str]:
        """
        调整图片大小
        
        Args:
            image_path (str): 原图片路径
            max_size (Tuple[int, int]): 最大尺寸 (width, height)
            output_path (str, optional): 输出路径，None 则覆盖原文件
            
        Returns:
            str: 处理后的图片路径，失败返回 None
        """
        try:
            with Image.open(image_path) as img:
                # 计算缩放比例
                img.thumbnail(max_size, Image.Resampling.LANCZOS)
                
                # 确定输出路径
                if output_path is None:
                    output_path = image_path
                
                # 保存图片
                img.save(output_path, optimize=True, quality=85)
                return output_path
                
        except Exception as e:
            print(f"图片调整大小失败: {e}")
            return None
    
    @staticmethod
    def get_image_info(image_path: str) -> Optional[dict]:
        """
        获取图片信息
        
        Args:
            image_path (str): 图片路径
            
        Returns:
            dict: 包含图片信息的字典，失败返回 None
        """
        try:
            with Image.open(image_path) as img:
                return {
                    'format': img.format,
                    'mode': img.mode,
                    'size': img.size,
                    'width': img.width,
                    'height': img.height,
                    'file_size': os.path.getsize(image_path)
                }
        except Exception as e:
            print(f"获取图片信息失败: {e}")
            return None
    
    @staticmethod
    def convert_format(image_path: str, target_format: str, 
                      output_path: Optional[str] = None) -> Optional[str]:
        """
        转换图片格式
        
        Args:
            image_path (str): 原图片路径
            target_format (str): 目标格式 (如 'JPEG', 'PNG', 'WEBP')
            output_path (str, optional): 输出路径，None 则自动生成
            
        Returns:
            str: 转换后的图片路径，失败返回 None
        """
        try:
            with Image.open(image_path) as img:
                # 如果是 RGBA 模式转换为 JPEG，需要转换为 RGB
                if target_format.upper() == 'JPEG' and img.mode == 'RGBA':
                    img = img.convert('RGB')
                
                # 确定输出路径
                if output_path is None:
                    base_name = os.path.splitext(image_path)[0]
                    output_path = f"{base_name}.{target_format.lower()}"
                
                # 保存为指定格式
                img.save(output_path, format=target_format.upper())
                return output_path
                
        except Exception as e:
            print(f"图片格式转换失败: {e}")
            return None
    
    @staticmethod
    def validate_image(image_path: str) -> bool:
        """
        验证图片文件是否有效
        
        Args:
            image_path (str): 图片路径
            
        Returns:
            bool: 图片是否有效
        """
        try:
            with Image.open(image_path) as img:
                img.verify()
                return True
        except Exception:
            return False
