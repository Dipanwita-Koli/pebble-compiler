
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        self.current = self.tokens[self.position]

    def advance(self):
        if self.current["type"] != "EOF":
            self.position += 1
            self.current = self.tokens[self.position]

    def match(self, token_type):
        if self.current["type"] == token_type:
            self.advance()
            return True
        return False

    def consume(self, token_type, message):
        if self.current["type"] == token_type:
            token = self.current
            self.advance()
            return token

        raise SyntaxError(
            f"{message} at line {self.current['line']}"
        )

    def parse(self):
        statements = []

        while self.current["type"] != "EOF":
            statements.append(self.statement())

        return {
            "type": "PROGRAM",
            "statements": statements
        }

    def statement(self):
        if self.current["type"] == "KEYWORD":
            if self.current["value"] == "let":
                return self.let_statement()

            if self.current["value"] == "print":
                return self.print_statement()

            if self.current["value"] == "if":
                return self.if_statement()

        raise SyntaxError(
            f"Invalid statement at line {self.current['line']}"
        )

    def let_statement(self):
        self.advance()

        name = self.consume(
            "IDENTIFIER", "Expected variable name"
        )

        self.consume("ASSIGN", "Expected '='")

        value = self.expression()

        self.consume("SEMICOLON", "Expected ';'")

        return {
            "type": "LET",
            "name": name["value"],
            "value": value
        }

    def print_statement(self):
        self.advance()

        self.consume("LPAREN", "Expected '('")

        value = self.expression()

        self.consume("RPAREN", "Expected ')'")

        self.consume("SEMICOLON", "Expected ';'")

        return {
            "type": "PRINT",
            "value": value
        }

    def if_statement(self):
        self.advance()

        self.consume("LPAREN", "Expected '(' after if")

        condition = self.comparison()

        self.consume("RPAREN", "Expected ')' after condition")

        self.consume("LBRACE", "Expected '{'")

        then_statements = self.block()

        else_statements = []

        if (
            self.current["type"] == "KEYWORD"
            and self.current["value"] == "else"
        ):
            self.advance()

            self.consume("LBRACE", "Expected '{' after else")

            else_statements = self.block()

        return {
            "type": "IF",
            "condition": condition,
            "then_branch": then_statements,
            "else_branch": else_statements
        }

    def block(self):
        statements = []

        while (
            self.current["type"] != "RBRACE"
            and self.current["type"] != "EOF"
        ):
            statements.append(self.statement())

        self.consume("RBRACE", "Expected '}'")

        return statements

    def comparison(self):
        left = self.expression()

        comparison_operators = (
            "GREATER",
            "LESS",
            "GREATER_EQUAL",
            "LESS_EQUAL",
            "EQUAL",
            "NOT_EQUAL"
        )

        if self.current["type"] not in comparison_operators:
            raise SyntaxError(
                f"Expected comparison operator at line {self.current['line']}"
            )

        operator = self.current["value"]
        self.advance()

        right = self.expression()

        return {
            "type": "COMPARISON",
            "operator": operator,
            "left": left,
            "right": right
        }

    def expression(self):
        node = self.term()

        while self.current["type"] in ("PLUS", "MINUS"):
            operator = self.current["value"]
            self.advance()
            right = self.term()

            node = {
                "type": "BINARY",
                "operator": operator,
                "left": node,
                "right": right
            }

        return node

    def term(self):
        node = self.factor()

        while self.current["type"] in ("MULTIPLY", "DIVIDE"):
            operator = self.current["value"]
            self.advance()
            right = self.factor()

            node = {
                "type": "BINARY",
                "operator": operator,
                "left": node,
                "right": right
            }

        return node

    def factor(self):
        if self.current["type"] == "NUMBER":
            token = self.current
            self.advance()

            return {
                "type": "NUMBER",
                "value": token["value"]
            }

        if self.current["type"] == "IDENTIFIER":
            token = self.current
            self.advance()

            return {
                "type": "IDENTIFIER",
                "name": token["value"]
            }

        if self.match("LPAREN"):
            node = self.expression()
            self.consume("RPAREN", "Expected ')'")
            return node

        raise SyntaxError(
            f"Invalid expression at line {self.current['line']}"
        )


def parse(tokens):
    parser = Parser(tokens)
    return parser.parse()
