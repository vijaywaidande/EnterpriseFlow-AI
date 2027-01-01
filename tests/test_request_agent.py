
from agents.request_agent import RequestAgent


def test_access_and_policy_request():

    agent = RequestAgent()

    result = agent.classify(
        "I need access to software. Check the company policy."
    )

    assert result.category == "access_and_policy"
    assert result.requires_tool is True
    assert result.requires_retrieval is True


def test_general_request():

    agent = RequestAgent()

    result = agent.classify("Hello, I need some help.")

    assert result.category == "general_request"


def test_empty_request():

    agent = RequestAgent()

    try:
        agent.classify("")
        assert False, "Expected ValueError"

    except ValueError:
        pass
