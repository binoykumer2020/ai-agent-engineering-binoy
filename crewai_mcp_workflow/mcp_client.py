from fastmcp import Client

async def connect():
    """
    Connect to the MCP server.
    
    """
    client = Client("server.py")
    await client.__aenter__()
    print("Connected to MCP server.")
    return client

async def disconnect(client):
    """
    Disconnect from the MCP server.
    """
    await client.__aexit__(None, None, None)
    print("Disconnected from MCP server.")

async def discover_tools(client):
    """
    Retrieve available tools on the MCP server.
    """
    tools = await client.list_tools()
    print("Discovered tools:", tools)
    return tools

async def execute_tool(client, tool_name, arguments = None):
    """
    Execute a tool on the MCP server.
    """
    if arguments is None:
        arguments = {}
    result = await client.call_tool(tool_name, arguments)
    print(f"Executed tool '{tool_name}' with result:", result)
    return result