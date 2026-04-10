from typing import TypedDict, List, Dict, Any, Optional, Annotated
from operator import add
from datetime import datetime

class AgentState(TypedDict):
    """
    定义Agent工作流的共享状态
    """
     #用户的初始任务
    task : str             
    #市场分析师生成的报告
    analysis_report : str   
    #内容创作者生成的文案草稿列表
    drafts : List[str]      
    #设计图地址
    image_url : str         
    #审核员决定和反馈
    review_decision : Optional[str]
    review_feedback : Optional[str]

    revision_count: int

    #发布官
    final_plan : Optional[str]




