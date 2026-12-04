class TACGenerator:
    def __init__(self):
        self.temp_count = 0
        self.code = []

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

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

        raise ValueError(f"Unknown expression type: {node_type}")


def generate_tac(ast):
    generator = TACGenerator()
    return generator.generate(ast)