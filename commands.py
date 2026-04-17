import webbrowser
import subprocess
import datetime
from config import WEBSITES, APPS
    

def open_website(site_name: str) -> str:
    site_name = site_name.lower().strip()

    if site_name in WEBSITES:
        webbrowser.open(WEBSITES[site_name])
        return f"Opening {site_name}."
    return f"Website '{site_name}' is not configured."


def open_app(app_name: str) -> str:
    app_name = app_name.lower().strip()

    if app_name in APPS:
        try:
            subprocess.Popen(APPS[app_name], shell=True)
            return f"Opening {app_name}."
        except Exception as error:
            return f"Could not open {app_name}: {error}"

    return f"App '{app_name}' is not configured."

def get_time() -> str:
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    return f"The time is {current_time}."


def get_date() -> str:
    current_date = datetime.datetime.now().strftime("%d %B %Y")
    return f"Today's date is {current_date}."


def process_command(command: str) -> str:
    command = command.lower().strip()

    if command.startswith("open "):
        target = command.replace("open ", "", 1).strip()

        if target in WEBSITES:
            return open_website(target)
        if target in APPS:
            return open_app(target)

        return f"I do not know how to open '{target}' yet."

    if command == "time":
        return get_time()

    if command == "date":
        return get_date()

    if command in ["exit", "quit", "bye"]:
        return "exit"

    return "Command not recognized."