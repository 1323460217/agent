from langchain_tavily import TavilySearch
def get_search_tool():
    """
    初始化并返回Tavily搜索工具。
    - k=5: 表示我们希望每次搜索返回5个结果。
    """
    search_tool = TavilySearch(k=5, description="一个可以搜索实时信息的工具，用于市场调研和热点分析")
    return search_tool

# 你可以在这里写一小段测试代码
if __name__ == '__main__':
    tool = get_search_tool()
    results = tool.invoke({"query": "2024年咖啡市场流行趋势"})
    for res in results:
        print(res)
        print("-" * 20)