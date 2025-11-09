from gmail_api import init_gmail_service, get_email_messages, get_email_message_details, mark_email_as_read

client_file = 'client_secret.json'
service = init_gmail_service(client_file)

messages = get_email_messages(service, max_results=500)

for msg in messages:
    details = get_email_message_details(service, msg['id'])
    if details:
        print(f'Subject: {details['subject']}')
        print(f'Sender: {details['sender']}')
        print(f'Recipients: {details['recipients']}')
        print(f'Body: {details['body']}')
        print(f'Snippet: {details['snippet']}')
        print(f'Date: {details['date']}')
        print(f'Star: {details['star']}')
        print(f'Label: {details['label']}')
        print("-" * 50)

        # Check if this message is unread, and if so, mark it as read
        if 'UNREAD' in details['label']:
            print(f"📧 Marking this unread message as read...")
            result = mark_email_as_read(service, msg['id'])
            if result:
                print("✅ Successfully marked as read!")
            else:
                print("❌ Failed to mark as read")
        else:
            print("📖 This message is already read")
        
        print("=" * 50)

print(f"\n🎯 Finished processing {len(messages)} messages!")