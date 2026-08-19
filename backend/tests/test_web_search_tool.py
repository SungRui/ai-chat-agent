from tools.web_search import web_search


def main():
    print("=== Web Search Tool Test ===")

    result = web_search(
        query="Python FastAPI",
        max_results=3,
    )

    print("success:", result["success"])
    print("query:", result["query"])
    print("count:", result["count"])

    for index, item in enumerate(
        result["results"],
        start=1,
    ):
        print(f"\n[{index}]")
        print("title:", item["title"])
        print("url:", item["url"])
        print("snippet:", item["snippet"])

    assert result["success"] is True
    assert result["query"] == "Python FastAPI"
    assert result["count"] <= 3

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
