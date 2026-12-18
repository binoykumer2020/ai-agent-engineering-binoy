from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("Time Server")

@mcp.tool() ### this is called MCP decorator for defining a tool

def current_time():
    """
    Returns the current date and time.
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

import random

@mcp.tool() ### this is called MCP decorator for defining a tool
def roll_dice():
    """
    Returns a six sided dice roll.
    """
    return random.randint(1, 6)

import secrets
import string

@mcp.tool() ### this is called MCP decorator for defining a tool
def generate_password(length: int =12):
    """
    Generates a random password of specified length.
    """
    alphabet = (string.ascii_letters + string.digits + string.punctuation)
   
    return "".join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    print("Starting MCP Server...")
    mcp.run()
