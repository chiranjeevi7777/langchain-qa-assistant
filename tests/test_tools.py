"""
Unit tests for the calculator tool.

Tests the safe_calculate function and Tool wrapper to ensure math operations
work correctly and dangerous operations are blocked.
"""

import pytest
import logging

from langchain_demo.tools import safe_calculate, calculator_tool, get_tools, call_tool

logging.basicConfig(level=logging.INFO)


class TestCalculator:
    """Test basic arithmetic operations."""

    def test_addition(self):
        """Test simple addition."""
        result = safe_calculate("5 + 3")
        assert result == 8.0, "5 + 3 should equal 8"

    def test_subtraction(self):
        """Test simple subtraction."""
        result = safe_calculate("10 - 4")
        assert result == 6.0, "10 - 4 should equal 6"

    def test_multiplication(self):
        """Test simple multiplication."""
        result = safe_calculate("6 * 7")
        assert result == 42.0, "6 * 7 should equal 42"

    def test_division(self):
        """Test simple division."""
        result = safe_calculate("20 / 4")
        assert result == 5.0, "20 / 4 should equal 5"

    def test_modulo(self):
        """Test modulo operation."""
        result = safe_calculate("10 % 3")
        assert result == 1.0, "10 % 3 should equal 1"

    def test_power(self):
        """Test exponentiation."""
        result = safe_calculate("2 ** 3")
        assert result == 8.0, "2 ** 3 should equal 8"

    def test_complex_expression(self):
        """Test complex expression with operator precedence."""
        result = safe_calculate("2 + 3 * 4")
        assert result == 14.0, "2 + 3 * 4 should equal 14 (respects precedence)"

    def test_negative_numbers(self):
        """Test operations with negative numbers."""
        result = safe_calculate("-5 + 3")
        assert result == -2.0, "-5 + 3 should equal -2"

    def test_unary_minus(self):
        """Test unary minus operator."""
        result = safe_calculate("-(5 + 3)")
        assert result == -8.0, "-(5 + 3) should equal -8"

    def test_float_arithmetic(self):
        """Test floating point arithmetic."""
        result = safe_calculate("3.5 + 2.5")
        assert result == 6.0, "3.5 + 2.5 should equal 6"

    def test_division_by_zero(self):
        """Test that division by zero raises an error."""
        with pytest.raises(ZeroDivisionError):
            safe_calculate("10 / 0")


class TestCalculatorSafety:
    """Test that dangerous operations are blocked."""

    def test_import_blocked(self):
        """Test that __import__ is blocked."""
        with pytest.raises(ValueError):
            safe_calculate("__import__('os')")

    def test_function_call_blocked(self):
        """Test that function calls are blocked."""
        with pytest.raises(ValueError):
            safe_calculate("abs(-5)")

    def test_attribute_access_blocked(self):
        """Test that attribute access is blocked."""
        with pytest.raises(ValueError):
            safe_calculate("(5).__class__")

    def test_invalid_syntax(self):
        """Test that invalid expressions raise appropriate errors."""
        with pytest.raises((ValueError, SyntaxError)):
            safe_calculate("5 +")

    def test_string_blocked(self):
        """Test that string operations are blocked."""
        with pytest.raises(ValueError):
            safe_calculate("'hello' + 'world'")


class TestToolWrapper:
    """Test the Tool class and tool registration."""

    def test_calculator_tool_is_callable(self):
        """Test that the calculator tool is callable."""
        result = calculator_tool("5 + 3")
        assert result == 8.0, "Tool should be callable and work"

    def test_calculator_tool_has_metadata(self):
        """Test that the tool has required metadata."""
        assert calculator_tool.name == "calculator"
        assert calculator_tool.description is not None
        assert len(calculator_tool.description) > 0

    def test_get_tools_returns_list(self):
        """Test that get_tools returns a list of tools."""
        tools = get_tools()
        assert isinstance(tools, list)
        assert len(tools) > 0, "Should have at least one tool"

    def test_calculator_in_tools_list(self):
        """Test that calculator is in the registered tools list."""
        tools = get_tools()
        tool_names = [tool.name for tool in tools]
        assert "calculator" in tool_names


class TestCallTool:
    """Test the call_tool function which bridges agent decisions to tools."""

    def test_call_calculator_tool(self):
        """Test calling calculator through call_tool function."""
        result = call_tool("calculator", "10 + 5")
        assert "15" in result or result == "15.0", "Should calculate and return result"

    def test_call_invalid_tool(self):
        """Test calling a tool that doesn't exist."""
        result = call_tool("nonexistent_tool", "input")
        assert "Unknown tool" in result or "ERROR" in result

    def test_call_tool_with_invalid_input(self):
        """Test calling calculator with invalid math."""
        result = call_tool("calculator", "5 +")
        assert "ERROR" in result or "error" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
