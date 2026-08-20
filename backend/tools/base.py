from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class ToolMetadata:
    name: str
    description: str
    category: str = "general"
    version: str = "1.0.0"
    risk_level: str = "low"
    timeout: int = 30
    permission: str = "public"


@dataclass(frozen=True)
class ToolDefinition:
    metadata: ToolMetadata
    function: Callable[..., Any]
    parameters: dict

    def to_openai_schema(self) -> dict:
        return {
            "type": "function",
            "function": {
                "name": self.metadata.name,
                "description": self.metadata.description,
                "parameters": self.parameters,
            },
        }

    def execute(self, **kwargs):
        return self.function(**kwargs)
