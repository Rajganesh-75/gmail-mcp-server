#!/usr/bin/env python3
"""
Gmail CLI Tool - Easy email management from terminal
"""

import sys
import json
from server import send_email, list_emails, read_email, search_emails

def show_help():
    print("""
Gmail CLI Tool - Usage:

📧 SEND EMAIL:
  python gmail_cli.py send <to> <subject> <body>
  Example: python gmail_cli.py send "test@gmail.com" "Hello" "This is a test"

📋 LIST EMAILS:
  python gmail_cli.py list [count]
  Example: python gmail_cli.py list 5

📖 READ EMAIL:
  python gmail_cli.py read <message_id>
  Example: python gmail_cli.py read "1991895ccced6d22"

🔍 SEARCH EMAILS:
  python gmail_cli.py search <query> [count]
  Example: python gmail_cli.py search "from:github.com" 5
""")

def main():
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    try:
        if command == "send":
            if len(sys.argv) != 5:
                print("❌ Usage: python gmail_cli.py send <to> <subject> <body>")
                sys.exit(1)
            
            to_email = sys.argv[2]
            subject = sys.argv[3]
            body = sys.argv[4]
            
            print(f"📧 Sending email to: {to_email}")
            print(f"📝 Subject: {subject}")
            print("⏳ Sending...")
            
            result = send_email(to_email, subject, body)
            print("✅ Email sent successfully!")
            print(f"📧 Message ID: {result['message_id']}")
            
        elif command == "list":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            print(f"📋 Listing {count} recent emails...")
            
            emails = list_emails(count)
            for i, email in enumerate(emails, 1):
                print(f"\n{i}. 📧 {email['subject']}")
                print(f"   From: {email['from']}")
                print(f"   Date: {email['date']}")
                print(f"   ID: {email['id']}")
                print(f"   Preview: {email['snippet'][:100]}...")
                
        elif command == "read":
            if len(sys.argv) != 3:
                print("❌ Usage: python gmail_cli.py read <message_id>")
                sys.exit(1)
            
            message_id = sys.argv[2]
            print(f"📖 Reading email: {message_id}")
            
            email = read_email(message_id)
            print(f"\n📧 Subject: {email['subject']}")
            print(f"👤 From: {email['from']}")
            print(f"👥 To: {email['to']}")
            print(f"📅 Date: {email['date']}")
            print(f"\n💬 Body:\n{email['body']}")
            
        elif command == "search":
            if len(sys.argv) < 3:
                print("❌ Usage: python gmail_cli.py search <query> [count]")
                sys.exit(1)
            
            query = sys.argv[2]
            count = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            print(f"🔍 Searching for: '{query}' (max {count} results)")
            
            emails = search_emails(query, count)
            if not emails:
                print("❌ No emails found matching your search.")
            else:
                for i, email in enumerate(emails, 1):
                    print(f"\n{i}. 📧 {email['subject']}")
                    print(f"   From: {email['from']}")
                    print(f"   Date: {email['date']}")
                    print(f"   ID: {email['id']}")
                    print(f"   Preview: {email['snippet'][:100]}...")
                    
        else:
            print(f"❌ Unknown command: {command}")
            show_help()
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
