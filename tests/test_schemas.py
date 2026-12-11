import pytest
from pydantic import ValidationError
from backend.schemas import ChatRequest

def test_valid_request():
    assert ChatRequest(message="Where is my order?").message == "Where is my order?"

def test_empty_message_rejected():
    with pytest.raises(ValidationError):
        ChatRequest(message="")

def test_long_message_rejected():
    with pytest.raises(ValidationError):
        ChatRequest(message="x" * 6001)
