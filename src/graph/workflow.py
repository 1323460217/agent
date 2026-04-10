from langgraph.graph import StateGraph, END
from src.graph.state import AgentState
from src.agents.analyst import run_analyst
from src.agents.creator import run_creator
from src.agents.designer import run_designer
from src.agents.reviewer import run_reviewer
from src.agents.scheduler import run_scheduler

def route_after_review(state:AgentState)->str:
    """
    根据审查员的决定，决定下一个节点。
    """
    print("---Routing after review---")

    # 获取修订次数
    revision_count = state.get('revision_count', 0)
    print(f"---Current Revision Count: {revision_count}---")

    if revision_count >= 2:
        print("---Max revisions reached. Ending workflow.---")
        return "scheduler"
    
    decision = state.get("review_decision")
    if decision =="approve":
        print("---Decision: Approve. Ending workflow.---")
        return "scheduler"
    else:
        print("---Decision: Revise. Returning to creator.---")
        return "content_creator"


def build_graph():
    """构建langgraph工作流"""
    workflow  = StateGraph(AgentState)

    workflow.add_node("market_analyst",run_analyst)
    workflow.add_node("content_creator",run_creator)
    workflow.add_node("visual_designer",run_designer)
    workflow.add_node("reviewer",run_reviewer)
    workflow.add_node("scheduler",run_scheduler)

    workflow.set_entry_point("market_analyst")

    workflow.add_edge("market_analyst","content_creator")
    workflow.add_edge("content_creator","visual_designer")
    workflow.add_edge("visual_designer","reviewer")
    workflow.add_edge("scheduler",END)

    workflow.add_conditional_edges(
        "reviewer",
        route_after_review,
        {
            "content_creator":"content_creator",
            "scheduler":"scheduler"
        }
    )


    #----完成编译图----
    #将边和结点编译成可运行对象
    app = workflow.compile()
    print("---LangGraph application compiled with Reviewer & Cycles")

    return app

if __name__ == '__main__':
    # 初始化一个app
    app = build_graph()

    # 定义一次运行的输入
    # 在LangGraph中，我们使用 .stream() 或 .invoke() 方法来运行图
    # 输入是一个字典，键必须是我们在AgentState中定义的字段
    inputs = {"task": "为一款新推出的低卡路里苏打水做一次小红书推广"}
    
    # 使用 .stream() 可以看到每一步的状态变化，非常适合调试
    for event in app.stream(inputs):
        for key, value in event.items():   #event.items()：将字典拆解为键值对。
            print(f"--- Event: {key} ---")
            if isinstance(value, dict):
                for k,v in value.items():
                    print(f"{k}:")
                    if isinstance(v,list):
                        for item in v:
                            print(item)
                    else:
                        print(v)
                    print("-"*20)
            else:
                # 如果不是目标结构，保持原样打印
                print(value)
            print("\n")

