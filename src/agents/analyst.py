"""
市场分析师 (Market Analyst Agent)
职责: 接收总监分配的调研任务。
工具: 使用网络搜索工具，研究目标产品的受众、竞争对手、行业趋势和社交媒体热点。
产出: 生成一份 Markdown 格式的市场分析报告，并将其存入向量数据库。
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from src.utils.load_prompt import load_prompt
from src.tools.search import get_search_tool
from src.graph.state import AgentState
from src.knowledge_base.vector_store import add_report_to_db





def run_analyst(state: AgentState) -> dict:
    """
    市场分析师Agent的节点函数。
    接收当前状态，执行分析，并返回更新后的状态。
    """

    print("---Executing Market Analyst---")
    task = state['task']

    #1.初始化工具   
    search_tool = get_search_tool()

    #2.初始化llm并绑定工具，同时使用tool_cho强制使用工具
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )
    llm_with_tools = llm.bind_tools([search_tool])

    #3.创建prompt模板
    analyst_prompt = load_prompt("src/prompts/analyst.prompt")
    prompt= ChatPromptTemplate.from_template(analyst_prompt)

    #4.创建Agent Chain（LCEL）
    # 它将prompt的输出传递给LLM，LLM调用工具，然后我们将工具的输出再传回给LLM进行总结
    def call_tool(ai_message): # 将参数名改为 ai_message 更清晰
        """
        解析AI助手的消息,并调用其请求的工具。
        """
        # 从AIMessage对象中提取工具调用列表
        tool_calls = ai_message.tool_calls
        if not tool_calls:
            # 如果模型没有决定调用工具，而是直接返回了文本，我们可以在这里处理
            # 在当前强制调用工具的设定下，这里理论上不会被触发
            return "Model decided not to call a tool."

        # 我们目前只处理第一个工具调用
        first_tool_call = tool_calls[0]
        tool_name = first_tool_call['name']
        tool_args = first_tool_call['args']
    
        print(f"---LLM wants to call tool: {tool_name} with args: {tool_args}---")
    
        # 查找并调用工具
        if tool_name == 'TavilySearch':
            return search_tool.invoke(tool_args)
    
        return f"Tool '{tool_name}' not found."
    
    chain = prompt | llm_with_tools | call_tool

    #5.执行Chain并获取报告
    search_results = chain.invoke({"task":task})

    #6.让LLM基于搜索结果生成最终报告
    final_report_prompt = ChatPromptTemplate.from_messages([
        ("human",f"这是我的任务:{task}"),
        ("ai",f"我已经为你进行搜索了，这是搜索到的信息：{search_results}"),
        ("human",f"请根据这些信息，并按照之前的指示，为我生成最终的市场分析报告。")
    ]
    )
    report_generator_chain = final_report_prompt | llm | StrOutputParser()
    final_report = report_generator_chain.invoke({
        "task":task,
        "search_results":str(search_results)
    })
    
    add_report_to_db(final_report, collection_name="marketing_reports", task=task)

    print("---Market Analyst Finished---")

    return {"analysis_report": final_report}





    

