from __future__ import annotations

import pytest

from markitdown._uri_utils import parse_data_uri


@pytest.mark.parametrize(
    ("uri", "expected"),
    [
        ("data:text/plain;base64,SGVsbG8%3D", b"Hello"),
        ("data:text/plain;base64,SGVs%0A%0AbG8=", b"Hello"),
        ("data:text/plain;base64,SGVsbG8%20=", b"Hello"),
        ("data:text/plain;base64,Pj8%2F", b">??"),
        ("data:text/plain;base64,Pj8%2B", b">?>"),
        ("data:text/plain;base64," + ("AAAA" * 16383) + "SGVsbG8%3D", (b"\x00\x00\x00" * 16383) + b"Hello"),
    ],
)
def test_parse_data_uri_base64_percent_decoded(uri: str, expected: bytes) -> None:
    """RFC 2397: base64 data URIs must be percent-decoded before base64 decoding."""
    mime_type, attrs, data = parse_data_uri(uri)
    assert mime_type == "text/plain"
    assert attrs == {}
    assert data == expected
