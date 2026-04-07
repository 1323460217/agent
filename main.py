from src.agents.analyst import run_analyst
from src.agents.creator import run_creator
from src.graph.state import AgentState

def main():
    # 初始任务
    initial_task = "为一款新推出的燕窝银耳冻干做社交媒体推广，目标用户是来重庆的游客。"
    
    # 1. 初始化状态
    # AgentState是一个字典，我们可以像这样初始化
    state = AgentState(
        task=initial_task,
        analysis_report="",
        drafts=[]
    )
    
    print(f"---Starting Workflow for Task: {state['task']}---")
    
    # 2. 运行市场分析师Agent
    # 它接收当前状态，返回一个包含更新内容的字典
    analyst_output = run_analyst(state)
    
    # 更新我们的主状态
    state.update(analyst_output)
    
    print("\n\n---Generated Analysis Report---")
    print(state['analysis_report'])
    
    # 3. 运行内容创作者Agent
    creator_output = run_creator(state)
    
    # 更新主状态
    state.update(creator_output)
    
    print("\n\n---Generated Content Draft---")
    print(state['drafts'][0])

    print("\n---Workflow Finished---")


if __name__ == '__main__':
    main()