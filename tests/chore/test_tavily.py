from tavily import TavilyClient
import os

from dotenv import load_dotenv 

load_dotenv()
assert os.getenv("TAVILY_API_KEY"), "TAVILY_API_KEY is not set"
def test_tavily_api():
    # 检查环境变量是否设置
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        print("错误：未设置TAVILY_API_KEY环境变量")
        return

    try:
        # 初始化客户端
        client = TavilyClient(api_key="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")
        
        # 执行简单搜索（查询内容可自定义）
        query = "测试Tavily API是否正常工作"
        response = client.search(query=query, search_depth="basic")  # basic模式更轻量
        
        # 打印结果
        print("搜索成功！结果如下：")
        print(f"查询：{query}")
        print(f"相关结果数量：{len(response['results'])}")
        # 打印第一条结果的标题和链接
        if response['results']:
            first_result = response['results'][0]
            print(f"第一条结果标题：{first_result['title']}")
            print(f"第一条结果链接：{first_result['url']}")
            
    except Exception as e:
        print(f"测试失败：{str(e)}")

if __name__ == "__main__":
    test_tavily_api()