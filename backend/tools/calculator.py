import ast
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    tree = ast.parse(expression, mode="eval")
    return _evaluate(tree.body)


def _evaluate(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("只允许数字")

    if isinstance(node, ast.BinOp):
        operator_func = OPERATORS.get(type(node.op))

        if not operator_func:
            raise ValueError("不支持的运算符")

        left = _evaluate(node.left)
        right = _evaluate(node.right)

        return operator_func(left, right)

    if isinstance(node, ast.UnaryOp):
        operator_func = OPERATORS.get(type(node.op))

        if not operator_func:
            raise ValueError("不支持的运算符")

        operand = _evaluate(node.operand)

        return operator_func(operand)

    raise ValueError("只允许数学表达式")
