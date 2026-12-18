from processing.products import classify_match
import pytest

"""
HIGH_LIMIT = 0.9
LOW_LIMIT = 0.6
"""

def test_confident():
    assert classify_match(1.0) == "confident"
def test_confident_limit():
    assert classify_match(0.9) == "confident"
def test_needsreview():
    assert classify_match(0.73) == "needs_review"
def test_needsreview_limit():
    assert classify_match(0.6) == "needs_review"
def test_notfound():
    assert classify_match(0.59) == "not_found"
def test_notfound_limit():
    assert classify_match(0) == "not_found"
