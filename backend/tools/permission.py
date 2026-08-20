from dataclasses import dataclass


class ToolPermissionDenied(PermissionError):
    """Tool permission denied."""


@dataclass(frozen=True)
class PermissionContext:
    permissions: frozenset[str]


class ToolPermissionPolicy:

    def is_allowed(
        self,
        permission: str,
        context: PermissionContext,
    ) -> bool:
        return permission in context.permissions

    def check(
        self,
        permission: str,
        context: PermissionContext,
    ):
        if not self.is_allowed(
            permission,
            context,
        ):
            raise ToolPermissionDenied(f"permission denied: {permission}")
