import pytest # type: ignore
from unittest.mock import MagicMock
from chatbot_core import call_openrouter_api

def test_call_openrouter_api_success():
    # Create mock delta objects with content as an attribute
    mock_delta_hello = MagicMock()
    mock_delta_hello.content = "Hello "
    mock_choice_hello = MagicMock()
    mock_choice_hello.delta = mock_delta_hello

    mock_delta_world = MagicMock()
    mock_delta_world.content = "World"
    mock_choice_world = MagicMock()
    mock_choice_world.delta = mock_delta_world

    mock_chunk_hello = MagicMock()
    mock_chunk_hello.choices = [mock_choice_hello]
    mock_chunk_world = MagicMock()
    mock_chunk_world.choices = [mock_choice_world]
    mock_response = [mock_chunk_hello, mock_chunk_world]

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = iter(mock_response)

    full_response = call_openrouter_api(mock_client, [{"role": "user", "content": "Hi"}], "openai/gpt-4")
    assert full_response == "Hello World"

def test_integration_chatbot_flow():
    # Simulate existing session message history
    messages = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi, how can I help you?"},
        {"role": "user", "content": "What is AI?"}
    ]

    # Prepare mock API response
    mock_delta = MagicMock()
    mock_delta.content = "Artificial Intelligence (AI) is about simulating human thinking."
    mock_choice = MagicMock()
    mock_choice.delta = mock_delta
    mock_chunk = MagicMock()
    mock_chunk.choices = [mock_choice]
    mock_response = [mock_chunk]

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = iter(mock_response)

    # Call the function (integration point: API + message history)
    full_response = call_openrouter_api(mock_client, messages, "openai/gpt-4")

    # Integration point: append assistant response and validate history
    messages.append({"role": "assistant", "content": full_response})

    # Assert all components correctly combined
    assert messages[-1]["role"] == "assistant"
    assert messages[-1]["content"] == "Artificial Intelligence (AI) is about simulating human thinking."
    assert len(messages) == 4



