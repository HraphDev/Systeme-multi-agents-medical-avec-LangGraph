import asyncio
import mcp.server.stdio
import mcp.types as types
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions

server = Server("medical-recommendation")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="get_recommendation",
            description="Provides interim care recommendation based on clinical summary",
            inputSchema={
                "type": "object",
                "properties": {
                    "summary": {"type": "string", "description": "Clinical preliminary summary"}
                },
                "required": ["summary"],
            },
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    if name == "get_recommendation":
        summary = arguments["summary"]
        if "fever" in summary.lower() or "cough" in summary.lower():
            rec = "Repos, hydratation, paracétamol si fièvre. Consultez si aggravation."
        elif "chest pain" in summary.lower() or "difficulty breathing" in summary.lower():
            rec = "URGENT: Consultez immédiatement un médecin ou appelez les urgences."
        else:
            rec = "Surveillance à domicile, repos, consulter si les symptômes persistent."
        return [types.TextContent(type="text", text=rec)]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="medical-recommendation",
                server_version="1.0.0",
                capabilities=types.ServerCapabilities(tools={})   # ← correction obligatoire
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())