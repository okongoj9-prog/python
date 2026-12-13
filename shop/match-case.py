
def handle_event(event):
    match event:
        case {"type": "notification",
              "channel": "email",
              "data": {"to": address}}:
            print(f"Sending email to {address}")
        case {"type": "notification",
              "channel": "sms",
              "data": {"phone": number}}:
            print(f"Sending SMS to {number}")
        case {"type": "notification",
              "channel": channel}:
            print(f"Unknow channel: {channel}")
        case _:
            print("Invalid event")

handle_event({"type": "notification", "channel":"email","data": {"to": "alex@exmple.com"}})
handle_event({"type": "notification", "channel":"sms","data": {"phone":"+254432438"}})
handle_event({"type": "notification", "channel": "fax"})
handle_event("hello")
 
        