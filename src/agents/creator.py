from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from src.utils.load_prompt import load_prompt
from src.graph.state import AgentState



def run_creator(state: AgentState) -> dict:
    """
    内容创作者Agent的节点函数。
    """
    print("---Executing Content Creator---")

    # 增加计数器
    revision_count = state.get('revision_count', 0) + 1
    print(f"---Revision Count: {revision_count}---")


    task = state['task']
    analysis_report = state['analysis_report']

    # 1. 初始化LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7) # 创作任务可以提高一点温度

    # 2. 创建Prompt模板
    prompt_template = load_prompt("src/prompts/creator.prompt")
    prompt = ChatPromptTemplate.from_template(prompt_template,template_format="jinja2")
    
    # 3. 创建Chain
    chain = prompt | llm | StrOutputParser()
    
    # 4. 动态构建输入，如果存在反馈则包含它
    invoke_input = {
        "task": task,
        "analysis_report": analysis_report,
        "review_feedback":state.get('review_feedback')
    }

    draft = chain.invoke(invoke_input)
    
    print("---Content Creator Finished---")
    #每次创作都清空旧的审核意见
    return {
        "drafts": [draft],
        "review_decision":None,
        "review_feedback":None,
        "revision_count": revision_count
        }