from tools.discovery import ToolDiscovery


def main():

    discovery = ToolDiscovery()

    cases = [
        "帮我计算 123 * 456",
        "帮我计算一下我的 BMI",
        "我的身高是175厘米，体重70公斤",
        "现在几点了？",
        "今天是什么日期？",
        "今天天气怎么样",
        "解析 JSON 数据",
        "读取 JSON 里的 user.name",
        "搜索 Python FastAPI 最新资料",
        "帮我搜索 Python FastAPI 是什么",
        "读取 sample.txt 文件",
        "帮我读取这个文本文件",
    ]

    for query in cases:

        print("\n================================")
        print("Query:", query)

        results = discovery.discover(query)

        if not results:
            print("No tools found")
            continue

        for item in results:
            tool = item["tool"]

            print(f"Tool: {tool.metadata.name}")

            print(f"Score: {item['score']}")

            print(f"Matched: {item['matched_keywords']}")

    print("\n================================")
    print("Top-K Test")

    results = discovery.discover_top_k(
        "帮我计算一下我的 BMI",
        top_k=1,
    )

    for item in results:
        print(
            item["tool"].metadata.name,
            item["score"],
        )


if __name__ == "__main__":
    main()
