from agent.error_classifier import ErrorClassifier

errors = [
    "TimeoutError",
    "NameError",
    "ZeroDivisionError",
    "PermissionError",
    "xxxError",
]


for error in errors:

    strategy = ErrorClassifier.classify(error)

    print(error, "------>", strategy)
