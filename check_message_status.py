from gmail_api import init_gmail_service, get_email_messages, get_email_message_details

client_file = 'client_secret.json'
service = init_gmail_service(client_file)

print("Getting messages to check their current status...")
messages = get_email_messages(service, max_results=5)

for i, msg in enumerate(messages, 1):
    details = get_email_message_details(service, msg['id'])
    if details:
        labels = details['label'].split(', ') if details['label'] else []
        is_unread = 'UNREAD' in labels
        
        print(f"Message {i}:")
        print(f"  ID: {msg['id']}")
        print(f"  Subject: {details['subject'][:50]}...")
        print(f"  Is UNREAD: {is_unread}")
        print(f"  All labels: {labels}")
        print("-" * 50)