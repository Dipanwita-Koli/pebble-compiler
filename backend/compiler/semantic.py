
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

        elif statement_type == "IF":
            self.check_condition(statement["condition"])

            original_table = self.symbol_table.copy()

            # Check the if branch
            self.symbol_table = original_table.copy()

            for item in statement["then_branch"]:
                self.check_statement(item)

            then_table = self.symbol_table.copy()

            # Check the else branch
            self.symbol_table = original_table.copy()

            for item in statement["else_branch"]:
                self.check_statement(item)

            else_table = self.symbol_table.copy()

            # Only variables available in both branches
            # remain available after the if-else statement.
            common_names = (
                set(then_table.keys())
                & set(else_table.keys())
            )

            self.symbol_table = {
                name: then_table[name]
                for name in common_names
                if then_table[name] == else_table[name]
            }

    def check_condition(self, node):
        if node["type"] != "COMPARISON":
            raise TypeError("Invalid condition")

        left_type = self.check_expression(node["left"])
        right_type = self.check_expression(node["right"])

        if left_type not in ("int", "float"):
            raise TypeError("Invalid left condition type")

        if right_type not in ("int", "float"):
            raise TypeError("Invalid right condition type")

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
                    if self.is_zero_expression(right_node):
                        raise ZeroDivisionError(
                            "Division by zero is not allowed"
                        )

            if "float" in (left_type, right_type):
                return "float"

            return "int"

        raise TypeError(
            f"Unknown expression type: {node_type}"
        )

    def is_zero_expression(self, node):
        if node["type"] == "NUMBER":
            return float(node["value"]) == 0

        if node["type"] == "BINARY":
            left = node["left"]
            right = node["right"]
            operator = node["operator"]

            if operator in ("+", "-"):
                return (
                    self.is_zero_expression(left)
                    and self.is_zero_expression(right)
                )

            if operator == "*":
                return (
                    self.is_zero_expression(left)
                    or self.is_zero_expression(right)
                )

        return False


def analyze(ast):
    analyzer = SemanticAnalyzer()
    return analyzer.analyze(ast)
