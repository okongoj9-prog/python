
class User:
    platform = "CodeStra"

    def __init__(self, name, email):
        self.name = name
        self.email = email

lex = User("lex", "lex@gmail.com")
sarah = User("Sarah", "sarah@gmail.com")
lex.platform = "lexHub"
print(lex.name)
print(sarah.name)

print(lex.platform)
print(sarah.platform)