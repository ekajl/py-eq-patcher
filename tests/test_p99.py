import httpx
import pytest
from py_eq_patcher import p99
from py_eq_patcher.exceptions import NoPatchFoundException


def test_get_latest_patch_finds_url_and_version_when_match(
        mock_p99_page_successful_transport):
    test_client = httpx.Client(transport=mock_p99_page_successful_transport)
    result = p99.get_latest_patch_set(client=test_client)

    assert result.url == "https://www.foobar.com/files/Foo99FilesV1.zip"
    assert result.version == "V1"


def test_get_latest_patch_set_raises_exception_when_no_match(
        mock_p99_page_no_match_transport):
    test_client = httpx.Client(transport=mock_p99_page_no_match_transport)
    with pytest.raises(NoPatchFoundException):
        p99.get_latest_patch_set(client=test_client)
