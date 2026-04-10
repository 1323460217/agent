from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from src.graph.state import AgentState
from src.utils.load_prompt import load_prompt
from src.tools.image_generate import generate_image





def run_designer(state:AgentState)->dict:
    print("---Executing Visual Designer---")

    #假设只生成一个draft
    draft = state["drafts"][0]

    #1.创建LLM Chain生成prompt
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.5
    )

    prompt_template = load_prompt("src/prompts/designer.prompt")
    prompt = ChatPromptTemplate.from_template(prompt_template)

    prompt_generator_chain = prompt | llm |StrOutputParser()
    image_generator_prompt = prompt_generator_chain.invoke({"draft":draft})

    print(f"---Generated DALL-E Prompt: {image_generator_prompt}---")

    #2.调用工具生成图片
    image_url = generate_image(image_generator_prompt)

    print("---Visual Designer Finished---")
    return {"image_url":image_url}