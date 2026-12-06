
# Pebble Compiler - Backend

## Overview
Pebble Compiler is a small custom programming language compiler built with Python and Flask.

## Technologies
- Python
- Flask
- Flask-CORS

## Project Structure
```text
backend/
├── app.py
├── requirements.txt
├── README.md
└── compiler/
    ├── __init__.py
    ├── lexer.py
    ├── parser.py
    ├── semantic.py
    └── tac_generator.py
```

## Supported Language Features
- Variable declaration using `let`
- Print statement
- Integer and decimal numbers
- Arithmetic operators: +, -, *, /
- Parentheses
- Semicolon

## Installation

```bash
python -m venv venv
```

Activate virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Backend

```bash
python app.py
```

Server URL:

http://127.0.0.1:5000

## API Endpoint

### Health Check
- Method: GET
- URL: `/api/health`

### Compile Code
- Method: POST
- URL: `/api/compile`
- Content-Type: application/json

Example request:

```json
{
  "code": "let x = 10 + 20; print(x);"
}
```

## Compiler Pipeline

1. Lexical Analysis
2. Syntax Analysis
3. Semantic Analysis
4. Three Address Code Generation
