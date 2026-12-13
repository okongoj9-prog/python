
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def show_profile(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")

    def update_email(self, new_email):
        self.email = new_email

alex = User("Alex", "alex@example.com")
alex.show_profile()

alex.update_email("alex.dev@example.com")
alex.show_profile()