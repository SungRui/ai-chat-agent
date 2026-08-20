from tools.registry import get_tool_definition
from tools.permission import ToolPermissionPolicy, PermissionContext


class ToolRuntime:

    def __init__(self, permission_context=PermissionContext):
        self.permission_context = permission_context
        self.permission_policy = ToolPermissionPolicy()

    def check_permission(self, tool_name: str):
        definition = get_tool_definition(tool_name)

        if not definition:
            raise Exception(f"tool {tool_name} not found")

        permission = definition.metadata.permission

        self.permission_policy.check(
            permission,
            self.permission_context,
        )

    def execute(self, tool_name, args):
        # 1. Permission Check
        self.check_permission(tool_name)

        # 2. 获取 Tool
        definition = get_tool_definition(tool_name)

        # 3. 执行
        return definition.execute(**args)
