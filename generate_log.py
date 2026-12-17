from lib.generate_log import fetch_data, generate_log


def main():
    post = fetch_data()
    title = post.get("title")
    body = post.get("body")
    if not isinstance(title, str) or not isinstance(body, str):
        raise ValueError("The API response must include a title and body.")

    generate_log([f"Post title: {title}", body])


if __name__ == "__main__":
    main()


__all__ = ["generate_log"]
