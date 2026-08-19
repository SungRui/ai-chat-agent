from tools.datetime_tool import get_current_datetime


def main():
    result = get_current_datetime()

    print("=== DateTime Tool Test ===")
    print("result:", result)

    assert isinstance(result, dict)
    assert "iso" in result
    assert "date" in result
    assert "time" in result
    assert "timezone" in result

    print("=== PASS ===")


if __name__ == "__main__":
    main()
