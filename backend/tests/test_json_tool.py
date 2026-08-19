from tools.json_tool import json_tool


def main():
    print("=== JSON Tool Test ===")

    data = '{"user":{"name":"Tom","age":30}}'

    # 1. parse
    result = json_tool(
        operation="parse",
        data=data,
    )

    print("\n[1] parse")
    print(result)

    assert result["success"] is True
    assert result["data"]["user"]["name"] == "Tom"

    # 2. get
    result = json_tool(
        operation="get",
        data=data,
        path="user.name",
    )

    print("\n[2] get user.name")
    print(result)

    assert result["success"] is True
    assert result["value"] == "Tom"

    # 3. nested field
    result = json_tool(
        operation="get",
        data=data,
        path="user.age",
    )

    print("\n[3] get user.age")
    print(result)

    assert result["value"] == 30

    # 4. invalid path
    try:
        json_tool(
            operation="get",
            data=data,
            path="user.address",
        )

    except KeyError as e:
        print("\n[4] invalid path")
        print(e)

    else:
        raise AssertionError("expected KeyError")

    # 5. invalid JSON
    try:
        json_tool(
            operation="parse",
            data='{"user":',
        )

    except ValueError as e:
        print("\n[5] invalid JSON")
        print(e)

    else:
        raise AssertionError("expected ValueError")

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
