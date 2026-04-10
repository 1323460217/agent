from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

from src.utils.load_prompt import load_prompt
from src.graph.state import AgentState

class ReviewResult(BaseModel):
    decision : str = Field(description="审查决定,'approve'或'revise'")
    feedback : str = Field(description="审查反馈和修改建议")

def run_reviewer(state: AgentState)->dict:
    print("---Executing Reviewer---")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    parser = JsonOutputParser(pydantic_object=ReviewResult)
    prompt_template = load_prompt("src/prompts/review.prompt")
    prompt = ChatPromptTemplate.from_template(
        prompt_template,
        template_format = "jinja2",
        partial_variables = {"format_instructions":
                             parser.get_format_instructions()}
    )

    chain = prompt | llm | parser

    result = chain.invoke({
        "task":state["task"],
        "draft":state["drafts"][0],
        "image_url":state["image_url"]
    })

    print(f"---Reviewer decision: {result['decision']}---")
    return {"review_decision":result['decision'],"review_feedback":result['feedback']}
