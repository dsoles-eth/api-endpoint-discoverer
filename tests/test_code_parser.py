import pytest
import sys
import os
from unittest import mock
import code_parser

# Fixtures for test data
@pytest.fixture
def flask_sample_code():
    return """
from flask import Flask
app = Flask(__name__)

@app.route('/users', methods=['GET'])
def get_users():
    return []

@app.route('/users/<id>', methods=['GET'])
def get_user(id):
    return {'id': id}
"""

@pytest.fixture
def express_sample_code():
    return """
const express = require('express');
const app = express();

app.get('/users', (req, res) => { res.json([]); });

app.get('/users/:id', (req, res) => { res.json({id: req.params.id}); });
"""

@pytest.fixture
def invalid_syntax_code():
    return "def missing_bracket("

@pytest.fixture
def empty_code():
    return ""

@pytest.fixture
def mock_ast_tree():
    tree = mock.MagicMock()
    tree.body = [
        mock.MagicMock(
            lineno=5,
            decorator_list=[],
            func_name='get_users'
        ),
        mock.MagicMock(
            lineno=9,
            decorator_list=[],
            func_name='get_user'
        )
    ]
    return tree

@pytest.fixture
def valid_routes():
    return [
        {'path': '/users', 'methods': ['GET']},
        {'path': '/users/<id>', 'methods': ['GET']}
    ]

# Tests for parse_file
class TestParseFile:

    def test_parse_file_success(self, flask_sample_code, tmp_path, monkeypatch):
        file_path = tmp_path / "test_app.py"
        file_path.write_text(flask_sample_code)
        monkeypatch.setattr(os, 'path', mock.MagicMock())
        monkeypatch.setattr(os.path, 'exists', mock.MagicMock(return_value=True))
        
        with mock.patch('code_parser.open', mock.mock_open(read_data=flask_sample_code)):
            result = code_parser.parse_file(str(file_path))
        
        assert result is not None
        assert 'routes' in result

    def test_parse_file_not_found(self):
        fake_path = "/nonexistent/path/file.py"
        with mock.patch('os.path.isfile', return_value=False):
            result = code_parser.parse_file(fake_path)
        
        assert result is None

    def test_parse_file_permission_error(self, tmp_path):
        file_path = tmp_path / "readonly.py"
        file_path.touch()
        file_path.chmod(0o000)
        
        with mock.patch('code_parser.open', side_effect=PermissionError("Denied")):
            result = code_parser.parse_file