messages = set()


def print_only_new(message):
    if message not in messages:
        print(message)
        messages.add(message)
