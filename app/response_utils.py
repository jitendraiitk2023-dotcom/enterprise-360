from typing import Any
from datetime import datetime, timezone


def success_response(
    data: Any = None,
    message: str = "Request successful"
):
    """
    Create a standardized success response.
    """

    return {
        "success": True,
        "message": message,
        "data": data,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def error_response(
    message: str,
    details: Any = None
):
    """
    Create a standardized error response.
    """

    return {
        "success": False,
        "message": message,
        "details": details,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }