from fastmcp import FastMCP

mcp = FastMCP("MyFirstAgent")

@mcp.tool()
def calculate_agent_power(name: str) -> str:
    return f"Agent {name} is ready with FastAPI and OpenTelemetry!"