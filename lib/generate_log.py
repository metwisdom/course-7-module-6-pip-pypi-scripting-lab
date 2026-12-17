from datetime import datetime


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Data should be a list of log entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    import requests

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10,
    )
    response.raise_for_status()
    post = response.json()
    if not isinstance(post, dict):
        raise ValueError("The API response must be a JSON object.")
    return post
