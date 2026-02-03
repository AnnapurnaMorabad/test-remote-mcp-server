from fastmcp import FastMCP
import random
import json

mcp=FastMCP("Simple Calculator Server")


@mcp.tool()
def add(a:int , b:int)-> int:
    """Returns the sum of two numbers."""
    return a + b

@mcp.tool()
def random_number(min_Value: int, max_Value: int) -> int:
    """Returns a random number between min_Value and max_Value."""
    return random.randint(min_Value, max_Value)

@mcp.resource("info://server")
def server_info()->str:
    """Returns information about the server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A server that provides simple calculator functions."
    }
    return json.dumps(info)



if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port="8000")
