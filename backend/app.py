
from flask import Flask, request, jsonify
from flask_cors import CORS

from compiler.lexer import tokenize
from compiler.parser import parse
from compiler.semantic import analyze
from compiler.tac_generator import generate_tac
from compiler.interpreter import execute_tac

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Pebble Compiler Backend is Running!"
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Compiler API is ready"
    })


@app.route("/api/compile", methods=["POST"])
def compile_code():
    try:
        data = request.get_json()

        if not data or "code" not in data:
            return jsonify({
                "status": "error",
                "message": "Source code is required"
            }), 400

        source_code = data["code"]

        tokens = tokenize(source_code)
        ast = parse(tokens)
        semantic_result = analyze(ast)
        tac = generate_tac(ast)

        execution_result = execute_tac(tac)

        return jsonify({
            "status": "success",
            "tokens": tokens,
            "ast": ast,
            "semantic": semantic_result,
            "three_address_code": tac,
            "program_output": execution_result["output"]
        })

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)
