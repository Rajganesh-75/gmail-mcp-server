#!/usr/bin/env python3
"""
Gmail MCP Server Runner
This script properly starts the Gmail MCP server for use with Goose
"""

import sys
import os

# Add the current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import and run the server
from server import mcp

if __name__ == "__main__":
    print("🚀 Starting Gmail MCP Server...", file=sys.stderr)
    print(f"📁 Working directory: {current_dir}", file=sys.stderr)
    print("✅ Server ready for connections", file=sys.stderr)
    
    # Run the MCP server
    mcp.run()
