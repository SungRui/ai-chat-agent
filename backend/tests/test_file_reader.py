from pathlib import Path

from tools.file_reader import (
    file_reader,
    ALLOWED_ROOT,
)


def main():

    print("=== File Reader Tool Test ===")

    # 1. 正常读取
    result = file_reader("sample.txt")

    print("\n[1] Normal read")
    print(result)

    assert result["success"] is True
    assert "Hello Agent!" in result["content"]

    # 2. 子目录
    subdir = ALLOWED_ROOT / "docs"
    subdir.mkdir(
        parents=True,
        exist_ok=True,
    )

    nested_file = subdir / "nested.txt"

    nested_file.write_text(
        "Nested file content.",
        encoding="utf-8",
    )

    result = file_reader("docs/nested.txt")

    print("\n[2] Nested file")
    print(result)

    assert result["success"] is True
    assert result["content"] == "Nested file content."

    # 3. 文件不存在
    try:
        file_reader("not_found.txt")

    except FileNotFoundError as e:
        print("\n[3] File not found")
        print(e)

    else:
        raise AssertionError("Expected FileNotFoundError")

    # 4. Path Traversal
    try:
        file_reader("../../.env")

    except PermissionError as e:
        print("\n[4] Path traversal blocked")
        print(e)

    else:
        raise AssertionError("Expected PermissionError")

    # 5. Absolute path
    try:
        file_reader(str(Path("/etc/passwd")))

    except PermissionError as e:
        print("\n[5] Absolute path blocked")
        print(e)

    else:
        raise AssertionError("Expected PermissionError")

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
