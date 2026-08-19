attempt_count = 0


def web_search_retry_test():
    global attempt_count

    attempt_count += 1

    print(f"[Web Search Retry Test] " f"attempt={attempt_count}")

    if attempt_count <= 2:
        raise TimeoutError("simulated web search timeout")

    return {
        "success": True,
        "attempt": attempt_count,
        "message": "simulated web search success",
    }


def reset():
    global attempt_count
    attempt_count = 0
