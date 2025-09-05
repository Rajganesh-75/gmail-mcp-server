#!/usr/bin/env python3
"""
Simple Gmail CLI tool
Usage: python send_email_cli.py <to> <subject> <body>
"""

import sys
from server import send_email

def main():
    if len(sys.argv) != 4:
        print("Usage: python send_email_cli.py <to> <subject> <body>")
        print("Example: python send_email_cli.py 'test@gmail.com' 'Hello' 'This is a test message'")
        sys.exit(1)
    
    to_email = sys.argv[1]
    subject = sys.argv[2]
    body = sys.argv[3]
    
    try:
        print(f"📧 Sending email to: {to_email}")
        print(f"📝 Subject: {subject}")
        print(f"💬 Body: {body}")
        print("⏳ Sending...")
        
        result = send_email(to_email, subject, body)
        
        print("✅ Email sent successfully!")
        print(f"📧 Message ID: {result['message_id']}")
        print(f"📬 Status: {result['status']}")
        
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
