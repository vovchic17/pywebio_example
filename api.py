import requests

BASE_URL = "http://127.0.0.1:8000"


def get_articles():
    r = requests.get(f"{BASE_URL}/articles")
    return r.json()


def get_article(id: int):
    r = requests.get(f"{BASE_URL}/article/{id}")
    return r.json()


def create_article(title: str, content: str):
    r = requests.post(
        f"{BASE_URL}/article",
        json={"title": title, "content": content},
    )
    return r.json()


def delete_article(id: int):
    r = requests.delete(f"{BASE_URL}/article/{id}")
    return r.json()


def edit_article(id: int, title: str, content: str):
    r = requests.put(
        f"{BASE_URL}/article/{id}",
        json={"title": title, "content": content},
    )
    return r.json()


def get_comments(article_id: int):
    r = requests.get(f"{BASE_URL}/comments/{article_id}")
    return r.json()


def get_comment(id: int):
    r = requests.get(f"{BASE_URL}/comment/{id}")
    return r.json()


def create_comment(author: str, text: str, article_id: int):
    r = requests.post(
        f"{BASE_URL}/comment",
        json={"author": author, "text": text, "article_id": article_id},
    )
    return r.json()


def delete_comment(id: int):
    r = requests.delete(f"{BASE_URL}/comment/{id}")
    return r.json()


def update_comment(id: int, author: str | None, text: str | None):
    r = requests.patch(
        f"{BASE_URL}/comment/{id}",
        json={"author": author, "text": text},
    )
    return r.json()
