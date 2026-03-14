import re
from typing import NamedTuple
import httpx
from bs4 import BeautifulSoup
from .exceptions import NoPatchFoundException


WEBSITE = "https://www.project1999.com/"
WEBSITE_TEXT_RE = "Patch Files"


class PatchSet(NamedTuple):
    url: str
    version: str


def get_latest_patch_set(url=WEBSITE, client=httpx.Client()):
    """Gets the latest P99 patch set.

    Parameters:
    url (str, optional): The url to get the patch information from
    client (httpx.Client, optional): The httpx client to use for requests 

    Returns:
    PatchSet: A named tuple returned by the page parser function.
    """
    response = client.get(url)
    response.raise_for_status()

    return _page_parser(response.text)


def _page_parser(html_text):
    """Parses the text of the P99 Webpage for patch information"""
    patch_version, patch_url = None, None
    soup = BeautifulSoup(html_text, "html.parser")
    patch_link = soup.find('a', string=re.compile(WEBSITE_TEXT_RE))

    if patch_link is None:
        raise NoPatchFoundException("No patch found")
    
    patch_version_search = re.search('\\(([^)]+)', patch_link.text)
    if patch_version_search:
        patch_version = patch_version_search.group(1)
        patch_url = patch_link.attrs.get("href")

    return PatchSet(patch_url, patch_version)
