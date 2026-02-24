import datetime


def log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("call_logs.txt", "a") as f:
        f.write(f"[{timestamp}] {message}\n")
        