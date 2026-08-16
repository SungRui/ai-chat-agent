from tools.calculator import calculate
from tools.bmi import calculate_bmi
from tools.test_recovery_tool import recovery_test
from tools.retry_test_tool import retry_test
from tools.retry_exhausted_tool import retry_exhausted
from tools.loop_test_tool import loop_test
from tools.unknown_error_tool import unknown_error

TOOLS = {
    "calculator": calculate,
    "bmi_calculator": calculate_bmi,
    "recovery_test": recovery_test,
    "retry_test": retry_test,
    "retry_exhausted": retry_exhausted,
    "loop_test": loop_test,
    "unknown_error": unknown_error,
}


def get_tool(name):
    return TOOLS.get(name)
