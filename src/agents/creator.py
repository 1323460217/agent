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
    task = state['task']
    analysis_report = state['analysis_report']

    # 1. 初始化LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0.7) # 创作任务可以提高一点温度

    # 2. 创建Prompt模板
    prompt_template = load_prompt("src/prompts/creator.prompt")
    prompt = ChatPromptTemplate.from_template(prompt_template)
    
    # 3. 创建Chain
    chain = prompt | llm | StrOutputParser()
    
    # 4. 执行Chain并获取文案
    draft = chain.invoke({
        "task": task,
        "analysis_report": analysis_report
    })
    
    print("---Content Creator Finished---")
    return {"drafts": [draft]}