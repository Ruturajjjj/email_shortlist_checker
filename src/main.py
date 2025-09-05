import time
from config_loader import loadConfig
from gmail_service import GmailService
from excel_processor import find_in_sheet, SearchStatus

def main():
    config = loadConfig()
    if not config:
        return
    
    gmail = GmailService(config)
    print("Successsfully connected to Gmail API")

    user_details = config['user_details']
    search_cols = config['search_columns']
    labels = config['gmail_labels']
    interval = config['check_interval_seconds']

    while True:
        print(f"\nChecking for unread emails... ({time.ctime()})")
        messages = gmail.search_unread_emails()

        if not messages:
            print("No new unread emails found.")
        else:
            print(f"Found {len(messages)} unread email(s).")
            for message in messages:
                msg_id = message['id']
                details = gmail.get_email_details(msg_id)
                payload = details.get('payload', {})
                parts = payload.get('parts', [])

                for part in parts:
                    if part.get('filename', '').endswith('.xlsx'):
                        print(f"Found Excel attachment: {part['filename']} in email {msg_id}")
                        attachment_id = part['body']['attachmentId']
                        attachment_data = gmail.get_attachment(msg_id, attachment_id)

                        status = find_in_sheet(attachment_data, user_details, search_cols)

                        if status == SearchStatus.FOUND:
                            print(f"SUCCESS: Found your details in {part['filename']}.")
                            gmail.apply_label(msg_id, labels['shortlisted'])
                        elif status == SearchStatus.NOT_FOUND:
                            print(f"INFO: Your details were not found in {part['filename']}.")
                            gmail.apply_label(msg_id, labels['not_shortlisted'])
                        break #to move to next email after processing
        
        print(f"Waiting for {interval} seconds before next check...")
        time.sleep(interval)

if __name__ == '__main__':
    main()