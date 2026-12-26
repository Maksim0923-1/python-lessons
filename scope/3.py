previous = None


def print_without_duplicates(message):
    global previous
    if message != previous:
        print(message)
        previous = message
