from tools.discovery import ToolDiscovery


class ToolSelector:

    def __init__(self, top_k: int = 3):
        self.top_k = top_k
        self.discovery = ToolDiscovery()

    def select(self, query: str):
        return self.discovery.discover_top_k(
            query,
            top_k=self.top_k,
        )

    def select_schemas(self, query: str):
        results = self.select(query)

        return [item["tool"].to_openai_schema() for item in results]
