from fetch import fetch_username,get_repos
import pytest
import requests
from unittest.mock import patch

def test_fetch_username():
    result = fetch_username("torvalds")
    assert result["login"] == "torvalds"

def test_empty_username():
    with pytest.raises(requests.HTTPError):
        fetch_username("")

@patch("fetch.requests.get")
def test_fetch_username_mocked(mockdata):
    result = mockdata.return_value.json.return_value = {"login": "ali", "name": "ali","public_repos": 42, "followers": 53}
    assert result == fetch_username("Anyone")

@patch("fetch.requests.get")
def test_error_username_fetch(mockdata):
    mockdata.return_value.raise_for_status.side_effect = requests.HTTPError("500 Error")
    with pytest.raises(requests.HTTPError):
        fetch_username("anyone")

@patch("fetch.requests.get")
def test_missing_value(mockdata):
    mockdata.return_value.json.return_value = {"login": "ali", "name": "ali",  "public_repos": 14}
    with pytest.raises(KeyError):
        fetch_username("anyone")

@patch("fetch.requests.get")
def test_type_error(mockdata):
    mockdata.return_value.json.return_value = ['ali', "name", 4 ,2]
    with pytest.raises(TypeError):
        fetch_username("anyone")

@patch("fetch.requests.get")
def test_repo_summary(mockdata):
    mockdata.return_value.json.return_value = [
                                                { "name": "ali", "stargazers_count":54, "updated_at": 53, "language": "python", "id": 24},
                                               { "name": "ali",  "stargazers_count":54, "updated_at": 53, "language": "python", "id": 62}
                                               ]
    expected = [
                { "name": "ali",  "stars":54, "last_updated": 53, "language": "python"},
                {"name": "ali",  "stars":54, "last_updated": 53, "language": "python"}
                ]
    assert expected == get_repos("anyone")

@patch("fetch.requests.get")
def test_empty_repo(mockdata):
    mockdata.return_value.json.return_value = []
