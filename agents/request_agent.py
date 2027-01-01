
from dataclasses import dataclass


@dataclass
class RequestResult:
    category: str
    requires_retrieval: bool
    requires_tool: bool


class RequestAgent:

    def classify(self, request: str) -> RequestResult:

        request = request.lower().strip()

        if not request:
            raise ValueError("Request cannot be empty")

        access_keywords = [
            "access",
            "permission",
            "account",
            "software"
        ]

        policy_keywords = [
            "policy",
            "procedure",
            "guideline"
        ]

        requires_tool = any(
            word in request for word in access_keywords
        )

        requires_retrieval = any(
            word in request for word in policy_keywords
        )

        if requires_tool and requires_retrieval:
            category = "access_and_policy"

        elif requires_tool:
            category = "access_request"

        elif requires_retrieval:
            category = "information_request"

        else:
            category = "general_request"

        return RequestResult(
            category=category,
            requires_retrieval=requires_retrieval,
            requires_tool=requires_tool
        )
