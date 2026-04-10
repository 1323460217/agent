from src.graph.workflow import build_graph
from dotenv import load_dotenv
import os
import uuid

load_dotenv() 
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("警告: OPENAI_API_KEY 环境变量未设置")
else:
    print(f"API 密钥已加载 (前8位: {api_key[:8]}...)")
def main():
    #初始化Langgraph
    app = build_graph()

    # 初始任务
    initial_task = "为一款新推出的燕窝银耳冻干做社交媒体推广，目标用户是来重庆的游客。"

    #设置输入
    inputs = {"task":initial_task}

    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    print(f"--- Starting Workflow for Task: '{initial_task}' ---")
    print(f"--- Thread ID for LangSmith: {thread_id} ---")

    final_state = {}
    for event in app.stream(inputs,config=config):
        for node_name, state_update in event.items():
            print(f"\n---Output from Node:{node_name}")
            if state_update:
                print(state_update)
                # print(state_update)
                final_state.update(state_update)
            else:
                # 打印一条信息，让我们知道这是一个空的控制流事件
                print(f"Node {node_name} produced no state update.")
                
            
    print("\n\n--- Workflow Finished! Final State: ---")
    
    if final_state:
        #打印分析报告
        print("\n---Generated Analysis Report---")
        print(final_state.get('analysis_report','Not generated.'))

        #打印文案草稿
        print("\n---Generated Content Draft---")
        drafts = final_state.get('drafts',[])
        if drafts:
            print(drafts[0])
        else:
            print("No drafes generated.")

if __name__ == '__main__':
    main()
