

class MailAdminClient:
    def create_user(self):
        pass

class MailUser:
    def __init__(self):
        self.box=[]

    def send_email(self,email,other):
        other.inbox.append(email)

    def clear_mailbox(self):
        self.box.clear()

    