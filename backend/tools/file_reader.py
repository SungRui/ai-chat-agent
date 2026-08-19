from pathlib import Path

# File Tool 允许访问的根目录
ALLOWED_ROOT = Path(__file__).resolve().parent.parent / "data" / "agent_files"

MAX_FILE_SIZE = 1024 * 1024  # 1 MB


def file_reader(path: str):
    """
    读取允许目录中的文本文件。

    path:
        相对于 data/agent_files 的文件路径。
        例如：
        sample.txt
        docs/example.txt
    """

    if not path or not path.strip():
        raise ValueError("文件路径不能为空")

    requested_path = Path(path)

    # 禁止绝对路径
    if requested_path.is_absolute():
        raise PermissionError("不允许使用绝对路径")

    # resolve 后进行真正的路径安全检查
    target_path = (ALLOWED_ROOT / requested_path).resolve()

    try:
        target_path.relative_to(ALLOWED_ROOT.resolve())
    except ValueError as e:
        raise PermissionError("禁止访问允许目录之外的文件") from e

    if not target_path.exists():
        raise FileNotFoundError(f"文件不存在: {path}")

    if not target_path.is_file():
        raise ValueError(f"目标不是文件: {path}")

    file_size = target_path.stat().st_size

    if file_size > MAX_FILE_SIZE:
        raise ValueError("文件大小超过 1 MB 限制")

    try:
        content = target_path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        raise ValueError("暂不支持非 UTF-8 文本文件") from e

    return {
        "success": True,
        "path": path,
        "size": file_size,
        "content": content,
    }
