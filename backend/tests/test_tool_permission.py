from tools.permission import (
    PermissionContext,
    ToolPermissionDenied,
    ToolPermissionPolicy,
)


def main():

    print("=== Tool Permission Test ===")

    policy = ToolPermissionPolicy()

    context = PermissionContext(
        permissions=frozenset(
            {
                "public",
                "network.search",
            }
        )
    )

    # 1. public permission
    print("\n[1] public")

    assert policy.is_allowed(
        "public",
        context,
    )

    policy.check(
        "public",
        context,
    )

    print("ALLOW")

    # 2. network permission
    print("\n[2] network.search")

    assert policy.is_allowed(
        "network.search",
        context,
    )

    policy.check(
        "network.search",
        context,
    )

    print("ALLOW")

    # 3. filesystem denied
    print("\n[3] filesystem.read")

    assert not policy.is_allowed(
        "filesystem.read",
        context,
    )

    try:
        policy.check(
            "filesystem.read",
            context,
        )

    except ToolPermissionDenied as e:
        print("DENIED")
        print(e)

    else:
        raise AssertionError("Expected ToolPermissionDenied")

    print("\n=== PASS ===")


if __name__ == "__main__":
    main()
