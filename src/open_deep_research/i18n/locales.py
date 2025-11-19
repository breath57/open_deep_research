"""语言环境定义."""

from enum import Enum


class Language(Enum):
    """支持的语言枚举."""
    
    ENGLISH = "en"
    CHINESE = "zh"
    # 未来可以添加更多语言
    # SPANISH = "es"
    # FRENCH = "fr"
    # JAPANESE = "ja"
    
    @classmethod
    def from_string(cls, lang_str: str) -> "Language":
        """从字符串创建 Language 枚举.
        
        Args:
            lang_str: 语言代码字符串（如 'en', 'zh', 'zh-CN', 'en-US'）
            
        Returns:
            Language: 对应的语言枚举
            
        Raises:
            ValueError: 不支持的语言代码
        """
        # 处理带区域的语言代码（如 zh-CN, en-US）
        lang_code = lang_str.lower().split('-')[0]
        
        for lang in cls:
            if lang.value == lang_code:
                return lang
        
        # 默认返回英文
        return cls.ENGLISH
    
    @classmethod
    def get_default(cls) -> "Language":
        """获取默认语言（英文）."""
        return cls.ENGLISH

