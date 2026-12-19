"""Naukri job content draft adapter.

This is NOT an MCP server/client and does NOT publish to Naukri.
Live posting requires authorised access from Naukri or an approved provider.
"""
def prepare_naukri_job(title: str, description: str, location: str) -> dict:
    if not title or not title.strip():
        raise ValueError("title must not be empty")
    if not description or not description.strip():
        raise ValueError("description must not be empty")
    if not location or not location.strip():
        raise ValueError("location must not be empty")
    return {
        "platform": "Naukri",
        "type": "Job vacancy",
        "title": title.strip(),
        "description": description.strip(),
        "location": location.strip(),
        "status": "Draft prepared - owner review required",
        "published": False,
    }
