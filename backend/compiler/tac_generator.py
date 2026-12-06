
class TACGenerator:
    def __init__(self):
        self.temp_count = 0
        self.label_count = 0
        self.code = []

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def new_label(self):
        self.label_count += 1
        return f"L{self.label_count}"

    def generate(self, ast):
        for statement in ast["statements"]:
            self.generate_statement(statement)

        return self.code

    def generate_statement(self, statement):
        statement_type = statement["type"]

        if statement_type == "LET":
            value = self.generate_expression(statement["value"])
            self.code.append(f"{statement['name']} = {value}")

        elif statement_type == "PRINT":
            value = self.generate_expression(statement["value"])
            self.code.append(f"print {value}")

        elif statement_type == "IF":
            self.generate_if_statement(statement)

    def generate_if_statement(self, statement):
        condition = statement["condition"]

        left = self.generate_expression(condition["left"])
        right = self.generate_expression(condition["right"])

        else_label = self.new_label()
        end_label = self.new_label()

        self.code.append(
            f"ifFalse {left} {condition['operator']} {right} goto {else_label}"
        )

        for item in statement["then_branch"]:
            self.generate_statement(item)

        if statement["else_branch"]:
            self.code.append(f"goto {end_label}")

        self.code.append(f"{else_label}:")

        for item in statement["else_branch"]:
            self.generate_statement(item)

        if statement["else_branch"]:
            self.code.append(f"{end_label}:")

    def generate_expression(self, node):
        node_type = node["type"]

        if node_type == "NUMBER":
            return node["value"]

        if node_type == "IDENTIFIER":
            return node["name"]

        if node_type == "BINARY":
            left = self.generate_expression(node["left"])
            right = self.generate_expression(node["right"])

            temp = self.new_temp()

            self.code.append(
                f"{temp} = {left} {node['operator']} {right}"
            )

            return temp

        raise ValueError(
            f"Unknown expression type: {node_type}"
        )


def generate_tac(ast):
    generator = TACGenerator()
    return generator.generate(ast)
