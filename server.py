#!/usr/bin/env python3
"""
Gmail MCP Server - Simple & Clean
"""

import base64
import os
from typing import Any, Dict, List

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from mcp.server.fastmcp import FastMCP

# Gmail API scopes
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify'
]

# Create MCP server
mcp = FastMCP("Gmail")

def get_gmail_service():
    """Get authenticated Gmail service."""
    creds = None
    
    # Load existing token
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # If no valid credentials, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                raise Exception("credentials.json not found. Download from Google Cloud Console.")
            
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    return build('gmail', 'v1', credentials=creds)

@mcp.tool()
def list_emails(count: int = 10) -> List[Dict[str, Any]]:
    """List recent emails from Gmail inbox."""
    service = get_gmail_service()
    
    results = service.users().messages().list(userId='me', maxResults=count).execute()
    messages = results.get('messages', [])
    
    emails = []
    for msg in messages:
        message = service.users().messages().get(userId='me', id=msg['id'], format='metadata').execute()
        headers = {h['name']: h['value'] for h in message['payload'].get('headers', [])}
        
        emails.append({
            'id': msg['id'],
            'subject': headers.get('Subject', 'No Subject'),
            'from': headers.get('From', 'Unknown'),
            'date': headers.get('Date', ''),
            'snippet': message.get('snippet', '')
        })
    
    return emails

@mcp.tool()
def read_email(message_id: str) -> Dict[str, Any]:
    """Read full content of an email."""
    service = get_gmail_service()
    
    message = service.users().messages().get(userId='me', id=message_id, format='full').execute()
    headers = {h['name']: h['value'] for h in message['payload'].get('headers', [])}
    
    # Extract body
    body = ""
    payload = message['payload']
    
    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                break
    elif payload['body'].get('data'):
        body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
    
    return {
        'id': message_id,
        'subject': headers.get('Subject', 'No Subject'),
        'from': headers.get('From', 'Unknown'),
        'to': headers.get('To', ''),
        'date': headers.get('Date', ''),
        'body': body
    }

@mcp.tool()
def send_email(to: str, subject: str, body: str) -> Dict[str, str]:
    """Send an email via Gmail."""
    import email.mime.text
    
    service = get_gmail_service()
    
    message = email.mime.text.MIMEText(body)
    message['to'] = to
    message['subject'] = subject
    
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    result = service.users().messages().send(
        userId='me',
        body={'raw': raw_message}
    ).execute()
    
    return {
        'status': 'sent',
        'message_id': result['id'],
        'to': to,
        'subject': subject
    }

@mcp.tool()
def search_emails(query: str, count: int = 10) -> List[Dict[str, Any]]:
    """Search emails using Gmail query syntax."""
    service = get_gmail_service()
    
    results = service.users().messages().list(userId='me', q=query, maxResults=count).execute()
    messages = results.get('messages', [])
    
    emails = []
    for msg in messages:
        message = service.users().messages().get(userId='me', id=msg['id'], format='metadata').execute()
        headers = {h['name']: h['value'] for h in message['payload'].get('headers', [])}
        
        emails.append({
            'id': msg['id'],
            'subject': headers.get('Subject', 'No Subject'),
            'from': headers.get('From', 'Unknown'),
            'date': headers.get('Date', ''),
            'snippet': message.get('snippet', '')
        })
    
    return emails

if __name__ == "__main__":
    mcp.run()
