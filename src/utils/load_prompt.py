from typing import Optional

def load_prompt(file_path: str) -> str:
    """
    从文件加载prompt文本
    
    Args:
        file_path: 提示词文件路径
        
    Returns:
        提示词文本内容
        
    Raises:
        FileNotFoundError: 当文件不存在时
        Exception: 当读取文件出错时
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"提示词文件未找到: {file_path}")
    except Exception as e:
        raise Exception(f"加载提示词文件时出错: {str(e)}")
