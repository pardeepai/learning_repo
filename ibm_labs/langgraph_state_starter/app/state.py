from typing import TypedDict
"""
AgentState is a shared data container passed between nodes.

Example state:
{
    "message": "Hello LangGraph",
    "processed_message": "",
    "word_count": 0
}

"""

class AgentState(TypedDict):
    message: str
    processed_message: str
    word_count: int