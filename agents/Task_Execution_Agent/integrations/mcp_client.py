"""Platform draft coordinator.

Despite the historical filename, this module currently coordinates local
draft adapters. It does not implement the MCP protocol.
"""
from integrations.linkedin_mcp import prepare_linkedin_announcement
from integrations.naukri_mcp import prepare_naukri_job

def prepare_platform_content(title: str, description: str, location: str) -> dict:
    return {
        "LinkedIn": prepare_linkedin_announcement(title, description),
        "Naukri": prepare_naukri_job(title, description, location),
    }
