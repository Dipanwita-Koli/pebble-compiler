
import re


class TACInterpreter:
    def __init__(self):
        self.variables = {}
        self.output = []

    def get_value(self, operand):
        operand = operand.strip()

        if operand in self.variables:
            return self.variables[operand]

        try:
            if "." in operand:
                return float(operand)
            return int(operand)
        except ValueError:
            raise ValueError(
                f"Invalid operand: {operand}"
            )

    def format_value(self, value):
        if isinstance(value, float) and value.is_integer():
            return str(int(value))

        return str(value)

    def evaluate_condition(self, condition):
        match = re.fullmatch(
            r"(.+?)\s*(>=|<=|==|!=|>|<)\s*(.+)",
            condition.strip()
        )

        if not match:
            raise ValueError("Invalid condition")

        left = self.get_value(match.group(1))
        operator = match.group(2)
        right = self.get_value(match.group(3))

        if operator == ">":
            return left > right
        elif operator == "<":
            return left < right
        elif operator == ">=":
            return left >= right
        elif operator == "<=":
            return left <= right
        elif operator == "==":
            return left == right
        elif operator == "!=":
            return left != right

    def execute(self, tac_code):
        labels = {}

        # First, collect label positions
        for index, instruction in enumerate(tac_code):
            instruction = instruction.strip()

            if instruction.endswith(":"):
                labels[instruction[:-1]] = index

        # Execute TAC instructions
        position = 0

        while position < len(tac_code):
            instruction = tac_code[position].strip()

            if instruction.endswith(":"):
                position += 1
                continue

            if instruction.startswith("print "):
                operand = instruction[6:].strip()
                value = self.get_value(operand)
                self.output.append(self.format_value(value))

            elif instruction.startswith("ifFalse "):
                condition_and_label = instruction[8:]

                condition, label = condition_and_label.rsplit(
                    " goto ", 1
                )

                if not self.evaluate_condition(condition):
                    if label not in labels:
                        raise ValueError(
                            f"Unknown label: {label}"
                        )

                    position = labels[label]
                    continue

            elif instruction.startswith("goto "):
                label = instruction[5:].strip()

                if label not in labels:
                    raise ValueError(
                        f"Unknown label: {label}"
                    )

                position = labels[label]
                continue

            elif "=" in instruction:
                variable, expression = instruction.split("=", 1)

                variable = variable.strip()
                expression = expression.strip()

                match = re.fullmatch(
                    r"(.+?)\s*([+\-*/])\s*(.+)",
                    expression
                )

                if match:
                    left = self.get_value(match.group(1))
                    operator = match.group(2)
                    right = self.get_value(match.group(3))

                    if operator == "+":
                        result = left + right
                    elif operator == "-":
                        result = left - right
                    elif operator == "*":
                        result = left * right
                    elif operator == "/":
                        if right == 0:
                            raise ValueError(
                                "Division by zero is not allowed"
                            )
                        result = left / right

                    self.variables[variable] = result

                else:
                    self.variables[variable] = self.get_value(expression)

            position += 1

        return {
            "output": self.output,
            "variables": self.variables
        }


def execute_tac(tac_code):
    interpreter = TACInterpreter()
    return interpreter.execute(tac_code)
