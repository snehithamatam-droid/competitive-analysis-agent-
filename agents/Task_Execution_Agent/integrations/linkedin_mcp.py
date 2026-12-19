"""LinkedIn recruitment content draft adapter.

This is NOT an MCP server/client and does NOT publish to LinkedIn.
Live publishing requires eligible, authorised LinkedIn API access.
"""
def prepare_linkedin_announcement(title: str, description: str) -> dict:
    _validate(title, description)
    return {
        "platform": "LinkedIn",
        "type": "Recruitment announcement",
        "title": title.strip(),
        "description": description.strip(),
        "status": "Draft prepared - owner review required",
        "published": False,
    }

def _validate(title, description):
    if not title or not title.strip():
        raise ValueError("title must not be empty")
    if not description or not description.strip():
        raise ValueError("description must not be empty")
