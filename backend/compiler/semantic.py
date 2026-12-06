
class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}

    def analyze(self, ast):
        for statement in ast["statements"]:
            self.check_statement(statement)

        return {
            "status": "success",
            "symbol_table": self.symbol_table
        }

    def check_statement(self, statement):
        statement_type = statement["type"]

        if statement_type == "LET":
            name = statement["name"]

            if name in self.symbol_table:
                raise ValueError(
                    f"Variable '{name}' is already declared"
                )

            value_type = self.check_expression(statement["value"])

            self.symbol_table[name] = value_type

        elif statement_type == "PRINT":
            self.check_expression(statement["value"])

    def check_expression(self, node):
        node_type = node["type"]

        if node_type == "NUMBER":
            value = node["value"]

            if "." in value:
                return "float"

            return "int"

        if node_type == "IDENTIFIER":
            name = node["name"]

            if name not in self.symbol_table:
                raise ValueError(
                    f"Variable '{name}' is not declared"
                )

            return self.symbol_table[name]

        if node_type == "BINARY":
            left_type = self.check_expression(node["left"])
            right_type = self.check_expression(node["right"])

            if left_type not in ("int", "float"):
                raise TypeError("Invalid left operand type")

            if right_type not in ("int", "float"):
                raise TypeError("Invalid right operand type")

            if node["operator"] == "/":
                right_node = node["right"]

                if right_node["type"] == "NUMBER":
                    if float(right_node["value"]) == 0:
                        raise ZeroDivisionError(
                            "Division by zero is not allowed"
                        )

                elif right_node["type"] == "BINARY":
                    # Check constant division expressions
                    if self.is_zero_expression(right_node):
                        raise ZeroDivisionError(
                            "Division by zero is not allowed"
                        )

            if "float" in (left_type, right_type):
                return "float"

            return "int"

        raise TypeError(f"Unknown expression type: {node_type}")

    def is_zero_expression(self, node):
        if node["type"] == "NUMBER":
            return float(node["value"]) == 0

        if node["type"] == "BINARY":
            left = node["left"]
            right = node["right"]
            operator = node["operator"]

            if operator in ("+", "-"):
                left_zero = self.is_zero_expression(left)
                right_zero = self.is_zero_expression(right)

                return left_zero and right_zero

            if operator == "*":
                return (
                    self.is_zero_expression(left)
                    or self.is_zero_expression(right)
                )

        return False


def analyze(ast):
    analyzer = SemanticAnalyzer()
    return analyzer.analyze(ast)
