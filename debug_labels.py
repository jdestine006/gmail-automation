from gmail_api import init_gmail_service

client_file = 'client_secret.json'
service = init_gmail_service(client_file)

# Get all labels to see what's available
label_results = service.users().labels().list(userId='me').execute()
labels = label_results.get('labels', [])

print("Available labels:")
for label in labels:
    print(f"ID: {label['id']}, Name: {label['name']}")