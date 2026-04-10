from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

from src.graph.state import AgentState
from src.utils.load_prompt import load_prompt

def run_scheduler(state:AgentState)->dict:
    """
    发布官Agent节点函数
    """
    print("---Executing Scheduler---")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    prompt_template = load_prompt("src/prompts/scheduler.prompt")
    prompt = ChatPromptTemplate.from_template(
        prompt_template,
        template_format = "jinja2"
    )

    chain = prompt | llm | StrOutputParser()

    final_plan = chain.invoke({
        "draft": state["drafts"][0],
        "image_url": state["image_url"]
    })

    print("---Scheduler Finished---")
    return {"final_plan":final_plan}


