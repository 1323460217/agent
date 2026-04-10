import chromadb
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
load_dotenv()

#使用持久化的ChromaDB客户端
client = chromadb.PersistentClient(path="./chroma_db")
embeddings = OpenAIEmbeddings()

def get_or_create_collection(collection_name: str):
    """获取或创建ChromaDB集合"""
    return Chroma(
        client=client,
        collection_name=collection_name,
        embedding_function=embeddings
    )

def add_report_to_db(report:str,collection_name:str,task:str):
    """将分析报告分割、嵌入并存入向量数据库"""
    print(f"---Adding report to ChromaDB collection: {collection_name}---")
    #1.创建向量数据库
    vectorstore = get_or_create_collection(collection_name)
    
    #2.分割
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    splits = text_splitter.split_text(report)
    
    #3.添加文档，并可以附带元数据
    vectorstore.add_texts(
        texts=splits, 
        metadatas=[{"source": "MarketAnalyst", "task": task} for _ in splits]
    )
    print("---Report added successfully!---")

def create_retriever(collection_name: str, k: int = 3):
    """
    为指定的集合创建一个检索器。
    """
    vectorstore = get_or_create_collection(collection_name)
    return vectorstore.as_retriever(search_kwargs={"k": k})