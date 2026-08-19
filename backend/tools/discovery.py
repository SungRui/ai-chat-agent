from tools.registry import list_tools

TOOL_KEYWORDS = {
    "calculator": {
        "计算": 3,
        "数学": 3,
        "乘": 2,
        "加": 2,
        "减": 2,
        "除": 2,
    },
    "bmi_calculator": {
        "bmi": 5,
        "体重": 4,
        "身高": 4,
        "肥胖": 3,
        "身体质量指数": 5,
    },
    "datetime": {
        "时间": 5,
        "日期": 5,
        "现在": 4,
        "当前时间": 6,
        "当前日期": 6,
        "几点": 5,
    },
    "json_tool": {
        "json": 6,
        "字段": 4,
        "数据": 3,
        "解析": 5,
        "读取": 4,
    },
    "web_search": {
        "搜索": 6,
        "搜索一下": 7,
        "查一下": 6,
        "查询": 4,
        "网上": 5,
        "互联网": 5,
        "最新": 6,
        "新闻": 5,
    },
    "file_reader": {
        "文件": 5,
        "读取文件": 7,
        "文件内容": 6,
        "文本文件": 6,
        "读取": 6,
    },
}


class ToolDiscovery:

    def discover(self, query: str):
        query = query.lower()

        results = []

        for tool in list_tools():

            score, matched_keywords = self._calculate_score(
                query,
                tool.metadata.name,
            )

            if score > 0:
                results.append(
                    {
                        "tool": tool,
                        "score": score,
                        "matched_keywords": matched_keywords,
                    }
                )

        results.sort(
            key=lambda item: item["score"],
            reverse=True,
        )

        return results

    def discover_top_k(
        self,
        query: str,
        top_k: int = 3,
    ):
        return self.discover(query)[:top_k]

    def _calculate_score(
        self,
        query: str,
        tool_name: str,
    ):
        keywords = TOOL_KEYWORDS.get(
            tool_name,
            {},
        )

        score = 0
        matched_keywords = []

        for keyword, weight in keywords.items():

            if keyword.lower() in query:
                score += weight
                matched_keywords.append(keyword)

        return score, matched_keywords
