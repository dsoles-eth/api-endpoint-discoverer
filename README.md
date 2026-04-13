# API Endpoint Discovery Tool

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)](https://pypi.org/project/api-endpoint-discoverer/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/your-org/api-endpoint-discoverer?style=social)](https://github.com/your-org/api-endpoint-discoverer)
[![PyPI Version](https://img.shields.io/pypi/v/api-endpoint-discoverer)](https://pypi.org/project/api-endpoint-discoverer/)
[![Downloads](https://static.pepy.tech/badge/api-endpoint-discoverer)](https://pepy.tech/project/api-endpoint-discoverer/)

## Description

**API Endpoint Discovery Tool** is a robust static analysis Command Line Interface (CLI) designed to automatically discover and document all API endpoints within a Python codebase without requiring the application to be running. Leveraging the Python `ast` module, this tool parses source code to extract route definitions from frameworks like Flask or FastAPI, generates OpenAPI 3.0 compliant specifications, and identifies potential security gaps. It is specifically built to assist backend developers, QA engineers, and security auditors in maintaining accurate API documentation and ensuring security compliance.

## Features

*   **Static Analysis**: Scans source code using Abstract Syntax Trees (AST) to map routes without runtime execution.
*   **Multi-Framework Support**: Automatically detects route decorators from Flask, FastAPI, and similar WSGI/ASGI frameworks.
*   **Security Scanning**: Analyzes endpoint decorators to flag routes lacking authentication or authorization logic.
*   **OpenAPI 3.0 Export**: Converts discovered endpoints into standard JSON or YAML specifications for downstream tooling.
*   **Baseline Comparison**: Compares current discovery against a stored reference file to identify breaking changes, new endpoints, or removed routes.
*   **Dependency Visualization**: Generates flow dependency graphs illustrating relationships between controllers, routes, and data models.
*   **Flexible Output**: Supports multiple reporting formats including CLI tables, JSON, and Markdown for documentation pipelines.

## Installation

Install the latest version via pip:

```bash
pip install api-endpoint-discoverer
```

*Requirements: Python 3.8 or higher.*

## Quick Start

To demonstrate the tool's capabilities, consider a standard Flask application (`app.py`):

```python
from flask import Flask, jsonify
from flask_jwt_extended import verify_jwt_in_request

app = Flask(__name__)

@app.route('/public/health')
def health():
    return jsonify(status="ok")

@app.route('/protected/users', methods=['GET'])
@verify_jwt_in_request
def get_users():
    return jsonify(users=[])
```