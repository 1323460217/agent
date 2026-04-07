from typing import TypedDict, List, Dict, Any, Optional, Annotated
from operator import add
from datetime import datetime

class AgentState(TypedDict):
    """
    定义Agent工作流的共享状态
    """
    task : str              #用户的初始任务
    analysis_report : str   #市场分析师生成的报告
    drafts : List[str]      # 内容创作者生成的文案草稿列表
