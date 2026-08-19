import json


def json_tool(
    operation: str,
    data: str,
    path: str | None = None,
):
    """
    JSON Tool

    operation:
        parse - 解析 JSON
        get   - 获取指定字段

    data:
        JSON 字符串

    path:
        get 操作时使用，例如 user.name
    """

    try:
        parsed = json.loads(data)
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON 格式错误: {e.msg}") from e

    if operation == "parse":
        return {
            "success": True,
            "data": parsed,
        }

    if operation == "get":
        if not path:
            raise ValueError("get 操作必须提供 path")

        current = parsed

        for key in path.split("."):
            if isinstance(current, dict):
                if key not in current:
                    raise KeyError(f"字段不存在: {key}")

                current = current[key]

            elif isinstance(current, list):
                try:
                    index = int(key)
                except ValueError as e:
                    raise ValueError(f"数组索引必须是数字: {key}") from e

                if index < 0 or index >= len(current):
                    raise IndexError(f"数组索引越界: {index}")

                current = current[index]

            else:
                raise ValueError(f"无法继续访问字段: {key}")

        return {
            "success": True,
            "path": path,
            "value": current,
        }

    raise ValueError(f"不支持的 operation: {operation}")
