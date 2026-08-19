from ddgs import DDGS
from ddgs.exceptions import RatelimitException, TimeoutException


def web_search(
    query: str,
    max_results: int = 5,
    simulate_failures: int = 0,
):
    if not query or not query.strip():
        raise ValueError("搜索关键词不能为空")

    if max_results < 1 or max_results > 10:
        raise ValueError("max_results 必须在 1 到 10 之间")

    # 测试注入：
    # 前 N 次调用模拟 TimeoutError。
    if simulate_failures > 0:
        raise TimeoutError("simulated web search timeout")

    try:
        results = DDGS(timeout=10).text(
            query.strip(),
            max_results=max_results,
        )

    except TimeoutException as e:
        raise TimeoutError("Web Search 请求超时") from e

    except RatelimitException as e:
        raise RuntimeError("Web Search 请求频率受到限制") from e

    except Exception as e:
        raise RuntimeError(f"Web Search 执行失败: {e}") from e

    normalized_results = []

    for item in results or []:
        normalized_results.append(
            {
                "title": item.get("title"),
                "url": item.get("href"),
                "snippet": item.get("body"),
            }
        )

    return {
        "success": True,
        "query": query.strip(),
        "count": len(normalized_results),
        "results": normalized_results,
    }
