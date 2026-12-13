
class Email:
    def send(self, msg):
        print(f"Email: {msg}")

class SMS:
    def send(self, msg):
        print(f"SMS: {msg}")

class Logger:
    def log(self, msg):
        print(f"[log] {msg}")

class Notifier:
    def __init__(self, channel, logger=None):
        self.channel = channel
        self.logger = logger

    def send(self, msg):
        if self.logger:
            self.logger.log(msg)
        self.channel.send(msg)

alert = Notifier(SMS(), Logger())
alert.send("Server down")
alert.channel = Email()
alert.send("Server back up")

class Slack:
    def send(self, msg):
        print(f"Slack: {msg}")

alert.channel = Slack()
alert.send("Deploy done")