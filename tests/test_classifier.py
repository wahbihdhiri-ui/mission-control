import pytest

from app.classifier import classify


@pytest.mark.parametrize(
    "text,category,priority",
    [
        ("SERVER DOWN", "infra", "high"),
        ("  password reset  ", "auth", "medium"),
        ("login outage", "infra", "high"),
        ("screen flicker", "unknown", "review"),
        ("wifi unstable", "network", "medium"),
        ("Router offline", "network", "medium"),
    ],
)
def test_classify(text, category, priority):
    assert classify(text) == dict(category=category, priority=priority)


@pytest.mark.parametrize("text", ["", "   "])
def test_empty(text):
    with pytest.raises(ValueError):
        classify(text)
