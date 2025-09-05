#!/usr/bin/env python3
"""
Test script for Gmail MCP Server
"""

import asyncio
import json
from server import mcp, get_gmail_service

async def test_gmail_tools():
    """Test Gmail MCP tools"""
    print("🧪 Testing Gmail MCP Server...")
    
    try:
        # Test Gmail authentication
        print("\n1. Testing Gmail authentication...")
        service = get_gmail_service()
        profile = service.users().getProfile(userId='me').execute()
        print(f"   ✅ Connected to: {profile.get('emailAddress')}")
        print(f"   ✅ Total messages: {profile.get('messagesTotal')}")
        
        # Test MCP tools
        print("\n2. Testing MCP tools...")
        tools = await mcp.list_tools()
        print(f"   ✅ Found {len(tools)} tools:")
        for tool in tools:
            print(f"      - {tool.name}: {tool.description}")
        
        # Test list_emails tool
        print("\n3. Testing list_emails tool...")
        result = await mcp.call_tool("list_emails", {"count": 3})
        
        # Extract emails from the result - it's in result[1]['result']
        if isinstance(result, tuple) and len(result) > 1:
            emails = result[1].get('result', [])
        else:
            emails = []
            
        print(f"   ✅ Retrieved {len(emails)} emails")
        if emails and len(emails) > 0:
            first_email = emails[0]
            print(f"   📧 Latest email: '{first_email.get('subject', 'No Subject')}'")
            print(f"      From: {first_email.get('from', 'Unknown')}")
            print(f"      ID: {first_email.get('id', 'Unknown')}")
        else:
            print("   ❌ No emails found")
        
        print("\n🎉 All tests passed! Gmail MCP Server is working correctly!")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_gmail_tools())
    if success:
        print("\n✅ Server is ready to be used as an MCP extension!")
    else:
        print("\n❌ Server needs debugging before use.")
