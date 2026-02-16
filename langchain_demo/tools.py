"""Simple tools: calculator."""

import logging
import ast
import operator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SAFE_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


def safe_calculate(expression: str) -> float:
    """Safely evaluate a math expression."""
    def evaluate_node(node):
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.BinOp):
            left = evaluate_node(node.left)
            right = evaluate_node(node.right)
            op = SAFE_OPS.get(type(node.op))
            if op is None:
                raise ValueError(f"Unsupported operation: {type(node.op).__name__}")
            return op(left, right)
        elif isinstance(node, ast.UnaryOp):
            operand = evaluate_node(node.operand)
            if isinstance(node.op, ast.USub):
                return -operand
            elif isinstance(node.op, ast.UAdd):
                return operand
            else:
                raise ValueError(f"Unsupported unary operator")
        else:
            raise ValueError(f"Disallowed operation: {type(node).__name__}")

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate_node(tree.body)
        return float(result)
    except Exception as e:
        logger.error(f"[ERROR] Calculator error: {e}")
        raise


class Tool:
    """Simple tool wrapper."""
    def __init__(self, name: str, func, description: str):
        self.name = name
        self.func = func
        self.description = description
    
    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)


calculator_tool = Tool(
    name="calculator",
    func=safe_calculate,
    description="A calculator tool for math. Input: math expression like '5 + 3 * 2'.",
)


def get_tools():
    """Return list of tools."""
    return [calculator_tool]


def call_tool(tool_name: str, tool_input: str) -> str:
    """Call a tool by name."""
    tools_dict = {tool.name: tool for tool in get_tools()}

    if tool_name not in tools_dict:
        return f"[ERROR] Unknown tool: {tool_name}"

    tool = tools_dict[tool_name]
    try:
        logger.info(f"[INFO] Using: {tool_name}")
        logger.info(f"  → Input: {tool_input}")
        result = tool(tool_input)
        logger.info(f"  → Result: {result}")
        return str(result)
    except Exception as e:
        error_msg = f"[ERROR] Tool {tool_name} failed: {str(e)}"
        logger.error(error_msg)
        return error_msg
