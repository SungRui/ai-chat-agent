from tools.web_search import web_search


def main():
    print("=== Web Search Failure Injection Test ===")

    try:
        web_search(
            query="Python FastAPI",
            max_results=3,
            simulate_failure=True,
        )

    except TimeoutError as e:
        print("Caught:", type(e).__name__)
        print("Message:", str(e))

        assert str(e) == "simulated web search timeout"

        print("=== PASS ===")
        return

    raise AssertionError("Expected TimeoutError")


if __name__ == "__main__":
    main()
