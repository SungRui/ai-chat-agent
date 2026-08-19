from tools.selector import ToolSelector


def main():

    selector = ToolSelector(top_k=1)

    cases = [
        "帮我计算 123 * 456",
        "帮我计算一下我的 BMI",
        "我的身高是175厘米，体重70公斤",
        "今天天气怎么样",
        "读取 sample.txt 文件",
    ]

    for query in cases:

        print("\n================================")
        print("Query:", query)

        selected = selector.select(query)

        if not selected:
            print("No tools selected")
            continue

        for item in selected:

            tool = item["tool"]

            print(
                "Selected:",
                tool.metadata.name,
            )

            print(
                "Score:",
                item["score"],
            )

            print(
                "Matched:",
                item["matched_keywords"],
            )

        schemas = selector.select_schemas(query)

        print("Schema count:", len(schemas))

        if schemas:
            print(
                "Schema tool:",
                schemas[0]["function"]["name"],
            )


if __name__ == "__main__":
    main()
