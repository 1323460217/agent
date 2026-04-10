import streamlit as st
import uuid
from src.graph.workflow import build_graph

# --- 页面配置 ---
st.set_page_config(page_title="智策·AI内容营销大师", layout="wide")
st.title("智策·AI内容营销大师 (CogniCampaign AI) 🤖")
st.markdown("##### 一个基于 LangGraph 的自主多智能体系统，输入营销目标，自动输出营销方案。")

# --- 初始化 ---
# 在 Streamlit 中，app 和 thread_id 需要在 session_state 中持久化
if "app" not in st.session_state:
    st.session_state.app = build_graph()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

# --- 侧边栏 ---
with st.sidebar:
    st.header("输入你的营销目标")
    task = st.text_area(
        "例如：为一款新推出的燕麦拿铁做社交媒体推广，目标用户是注重健康生活的年轻白领。",
        height=150,
        key="task_input"
    )
    start_button = st.button("🚀 开始生成营销方案")
    st.markdown("---")
    st.markdown("###### [项目GitHub地址](https://github.com/your_username/your_repo)") # 替换成你自己的地址

# --- 主界面 ---
if start_button and task:
    # 开始新一轮的生成，重置状态
    st.session_state.thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": st.session_state.thread_id}}
    
    # 清空之前的显示
    st.empty() 
    
    # 创建用于显示内容的容器
    final_plan_container = st.empty()
    status_container = st.empty()
    
    with st.spinner("⏳ AI 团队正在工作中，请稍候..."):
        try:
            for event in st.session_state.app.stream({"task": task}, config=config):
                for node_name, state_update in event.items():
                    # 实时显示Agent状态更新
                    status_container.info(f"⚙️ 节点 '{node_name}' 正在工作...")
                    
                    # 如果有最终计划，就显示出来
                    if "final_plan" in state_update and state_update["final_plan"]:
                        final_plan = state_update["final_plan"]
                        final_plan_container.markdown("### 营销活动日历")
                        final_plan_container.markdown(final_plan)
                        
                        # 从state中找到图片URL并显示
                        if "image_url" in state_update and state_update["image_url"]:
                             final_plan_container.image(state_update["image_url"], caption="AI生成配图", width=400)
                        
                        status_container.success("🎉 营销方案生成完毕！")

        except Exception as e:
            st.error(f"执行过程中出现错误: {e}")

elif not task and start_button:
    st.warning("请输入你的营销目标！")