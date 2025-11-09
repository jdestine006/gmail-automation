from gmail_api import init_gmail_service, get_email_messages, mark_email_as_read, get_email_message_details

client_file = 'client_secret.json'
service = init_gmail_service(client_file)

print("Getting messages...")
messages = get_email_messages(service, max_results=5)

if messages:
    print(f"Found {len(messages)} messages")
    
    # Find the first UNREAD message
    unread_found = False
    for i, msg in enumerate(messages, 1):
        details = get_email_message_details(service, msg['id'])
        if 'UNREAD' in details['label']:
            print(f"Found UNREAD message #{i}: {msg['id']}")
            print(f"Subject: {details['subject'][:50]}...")
            print("Attempting to mark as read...")
            
            result = mark_email_as_read(service, msg['id'])
            print(f"Result: {result}")
            
            if result:
                print("SUCCESS! Check your Gmail - this message should now be marked as read!")
            else:
                print("FAILED! Something went wrong.")
            
            unread_found = True
            break
    
    if not unread_found:
        print("No unread messages found in the first 5 messages.")
        
else:
    print("No messages found")