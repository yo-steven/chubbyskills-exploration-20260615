#!/usr/bin/env python3
"""Tests for wechat-article-ingest/scripts/extract.py."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from extract import clean_text, extract_metadata


def test_clean_text_removes_excessive_newlines():
    assert clean_text("Line1\n\n\nLine2") == "Line1\n\nLine2"
    assert clean_text("No change") == "No change"


def test_clean_text_removes_page_numbers():
    assert clean_text("Text\n123\nmore") == "Text\nmore"
    assert clean_text("Page 1\ncontent") == "Page 1\ncontent"  # only standalone digits


def test_clean_text_removes_footer_patterns():
    result = clean_text("Some text\n关注我们\nmore")
    assert "关注" not in result
    result = clean_text("分享\n点赞\n在看\nend")
    assert "分享" not in result


def test_extract_metadata_title_from_first_line():
    text = "Important Article Title\nAuthor: John\n..."
    meta = extract_metadata(text, "dummy.pdf")
    assert meta['title'] == "Important Article Title"


def test_extract_metadata_author():
    text = "Author: John Doe\nContent..."
    meta = extract_metadata(text, "dummy.pdf")
    assert meta['author'] == "John Doe"


def test_extract_metadata_fallback_title():
    meta = extract_metadata("Short", "myfile.pdf")
    assert meta['title'] == "myfile"


def test_extract_metadata_empty_author():
    meta = extract_metadata("No author line", "test.pdf")
    assert meta['author'] == ''
