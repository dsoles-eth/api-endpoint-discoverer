import pytest
from unittest import mock
import endpoint_extractor


@pytest.fixture
def sample_get_code():
    return """
@app.get('/users')
def get_users():
    pass
"""


@pytest.fixture
def sample_post_code():
    return """
@app.post('/users')
def create_user():
    pass
"""


@pytest.fixture
def mixed_code():
    return """
@app.get('/health')
def health():
    return 'ok'

@app.post('/users')
def create_user():
    pass
"""


@pytest.fixture
def endpoints_data():
    return [
        {'method': 'GET', 'path': '/users'},
        {'method': 'POST', 'path': '/create'}
    ]


class TestExtractEndpoints:
    def test_extract_get_endpoints(self, sample_get_code):
        result = endpoint_extractor.extract_endpoints(sample_get_code)
        assert len(result) == 1
        assert result[0]['method'] == 'GET'
        assert result[0]['path'] == '/users'

    def test_extract_post_endpoints(self, sample_post_code):
        result = endpoint_extractor.extract_endpoints(sample_post_code)
        assert len(result) == 1
        assert result[0]['method'] == 'POST'
        assert result[0]['path'] == '/users'

    def test_extract_mixed_endpoints(self, mixed_code):
        result = endpoint_extractor.extract_endpoints(mixed_code)
        assert len(result) == 2
        methods = [item['method'] for item in result]
        assert 'GET' in methods
        assert 'POST' in methods


class TestReadSourceFile:
    def test_read_file_success(self):
        with mock.patch('endpoint_extractor.open', mock.mock_open(read_data='test')):
            content = endpoint_extractor.read_source_file('/fake/path.txt')
            assert content == 'test'

    def test_read_file_not_found(self):
        with mock.patch('endpoint_extractor.open', side_effect=FileNotFoundError):
            with pytest.raises(FileNotFoundError):
                endpoint_extractor.read_source_file('/nonexistent/path.txt')

    def test_read_file_permission_error(self):
        with mock.patch('endpoint_extractor.open', side_effect=PermissionError):
            with pytest.raises(PermissionError):
                endpoint_extractor.read_source_file('/denied/path.txt')


class TestValidateEndpoints:
    def test_validate_endpoints_success(self, endpoints_data):
        with mock.patch('endpoint_extractor.requests.post') as mock_post:
            mock_response = mock.Mock()
            mock_response.json.return_value = {'status': 'valid'}
            mock_post.return_value = mock_response
            
            result = endpoint_extractor.validate_endpoints(endpoints_data)
            
            assert result is True
            mock_post.assert_called_once()

    def test_validate_endpoints_failure(self, endpoints_data):
        with mock.patch('endpoint_extractor.requests.post') as mock_post:
            mock_response = mock.Mock()
            mock_response.json.return_value = {'status': 'invalid'}
            mock_response.raise_for_status.side_effect = Exception
            mock_post.return_value = mock_response
            
            with pytest.raises(Exception):
                endpoint_extractor.validate_endpoints(endpoints_data)

    def test_validate_endpoints_network_timeout(self, endpoints_data):
        with mock.patch('endpoint_extractor.requests.post') as mock_post:
            mock_post.side_effect = endpoint_extractor.requests.exceptions.Timeout()
            
            with pytest.raises(endpoint_extractor.requests.exceptions.Timeout):
                endpoint_extractor.validate_endpoints(endpoints_data)