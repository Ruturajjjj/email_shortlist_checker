import os.path
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

class GmailService:
    def __init__(self, config):
        self.scopes = config['gmail_api']['scopes']
        self.creds_path = config['gmail_api']['credentials_path']
        self.token_path = config['gmail_api']['token_path']
        self.service = self.authenticate()
        self.label_ids = self._get_label_ids(config['gmail_labels'])
    
    def authenticate(self):
        creds = None
        if os.path.exists(self.token_path):
            creds = Credentials.from_authorized_user_file(self.token_path, self.scopes)
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(self.creds_path, self.scopes)
                creds = flow.run_local_server(port=0)
            with open(self.token_path, 'w') as token:
                token.write(creds.to_json())
        
        return build('gmail', 'v1', credentials=creds)
    
    def _get_label_ids(self, label_names):
        results = self.service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        label_map = {name: l_id for l in labels for name, l_id in label_names.items() if l['name'] == name}
        return label_map

    def search_unread_emails(self):
        query = 'is:unread'
        results = self.service.users().messages().list(userId='me', q=query).execute()
        return results.get('messages', [])

    def get_email_details(self, message_id):
        return self.service.users().messages().get(userId='me', id=message_id).execute()

    def get_attachment(self, message_id, attachment_id):
        attachment = self.service.users().messages().attachments().get(
            userId='me', messageId=message_id, id=attachment_id
        ).execute()
        return base64.urlsafe_b64decode(attachment['data'].encode('UTF-8'))

    def apply_label(self, message_id, label_name):
        label_id = self.label_ids.get(label_name)
        if not label_id:
            print(f"Label '{label_name}' not found in your Gmail account.")
            return

        body = {'addLabelIds': [label_id], 'removeLabelIds': ['UNREAD']}
        self.service.users().messages().modify(userId='me', id=message_id, body=body).execute()
        print(f"Applied label '{label_name}' to message {message_id}")