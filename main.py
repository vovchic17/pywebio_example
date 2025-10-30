from datetime import datetime

from pywebio import start_server
from pywebio.input import actions, input, input_group, textarea
from pywebio.output import (
    clear,
    put_buttons,
    put_column,
    put_html,
    put_markdown,
    put_row,
    put_text,
)

import api


def convert_dt(dt: str):
    return datetime.fromisoformat(dt).strftime("%d.%m.%Y %H:%M")


def edit_article(article_id: int):
    clear()
    article = api.get_article(article_id)
    put_markdown(f"## ✏️ Редактирование статьи #{article_id}")
    data = input_group(
        "Измените поля и нажмите 'Отправить'",
        [
            input("Заголовок", name="title", value=article["title"]),
            textarea("Содержание", name="content", value=article["content"], rows=10),
        ],
        cancelable=True,
    )
    if data is None:
        show_article(article_id)
        return
    action = actions(
        label="Сохранить изменения?",
        buttons=[
            {"label": "✅ Сохранить", "value": "save", "color": "success"},
            {"label": "❌ Отмена", "value": "cancel"},
        ],
    )
    if action == "save":
        api.edit_article(article_id, data["title"], data["content"])
        put_text("✅ Статья успешно обновлена.")
        put_buttons(["← Назад к статье"], [lambda: show_article(article_id)])
    else:
        show_article(article_id)


def delete_article(article_id: int):
    confirm = actions(
        label="Вы уверены, что хотите удалить статью?",
        buttons=[
            {"label": "❌ Удалить", "value": True, "color": "danger"},
            {"label": "✅ Отмена", "value": False},
        ],
    )
    if confirm:
        api.delete_article(article_id)
        put_text("🗑️ Статья удалена.")
        main()
    else:
        show_article(article_id)


def create_comment(article_id: int):
    clear()
    put_markdown("### 💬 Новый комментарий")
    data = input_group(
        "Введите данные комментария",
        [
            input("Автор", name="author", placeholder="Ваше имя"),
            textarea("Текст", name="text", rows=4, placeholder="Ваш комментарий..."),
        ],
    )
    if data is None:
        show_article(article_id)
        return
    action = actions(
        "Добавить комментарий?",
        buttons=[
            {"label": "✅ Да", "value": "save", "color": "success"},
            {"label": "❌ Отмена", "value": "cancel"},
        ],
    )
    if action == "save":
        api.create_comment(data["author"], data["text"], article_id)
        put_text("✅ Комментарий добавлен.")
    show_article(article_id)


def edit_comment(article_id: int, comment_id: int):
    comment = api.get_comment(comment_id)
    clear()
    put_markdown("### ✏️ Редактирование комментария")
    data = input_group(
        "Измените данные",
        [
            input("Автор", name="author", value=comment["author"]),
            textarea("Текст", name="text", value=comment["text"], rows=4),
        ],
    )
    if data is None:
        show_article(article_id)
        return
    action = actions(
        "Сохранить изменения?",
        buttons=[
            {"label": "💾 Сохранить", "value": "save", "color": "success"},
            {"label": "❌ Отмена", "value": "cancel"},
        ],
    )
    if action == "save":
        api.update_comment(comment_id, data["author"], data["text"])
        put_text("✅ Комментарий обновлён.")
    show_article(article_id)


def delete_comment(article_id: int, comment_id: int):
    confirm = actions(
        "Удалить комментарий?",
        buttons=[
            {"label": "🗑️ Да, удалить", "value": True, "color": "danger"},
            {"label": "Отмена", "value": False},
        ],
    )
    if confirm:
        api.delete_comment(comment_id)
        put_text("🗑️ Комментарий удалён.")
    show_article(article_id)


def show_comments(article_id: int):
    put_markdown("### 💭 Комментарии")
    comments = api.get_comments(article_id)
    if not comments:
        put_text("Комментариев пока нет.")
    else:
        for c in comments:
            created = convert_dt(c["created_at"])
            put_markdown(f"**{c['author']}** — _{created}_")
            put_text(c["text"])
            put_buttons(
                [
                    {"label": "✏️ Редактировать", "value": c["id"]},
                    {"label": "🗑️ Удалить", "value": c["id"]},
                ],
                onclick=[
                    lambda cid=c["id"]: edit_comment(article_id, cid),
                    lambda cid=c["id"]: delete_comment(article_id, cid),
                ],
                small=True,
            )
            put_html("<hr>")
    put_buttons(["💬 Добавить комментарий"], [lambda: create_comment(article_id)])


def show_article(article_id: int):
    clear()
    article = api.get_article(article_id)
    created = convert_dt(article["created_at"])
    put_row(
        [
            put_buttons(["← Назад к списку"], [main]),
            put_buttons(
                [
                    {
                        "label": "Редактировать",
                        "color": "warning",
                        "value": article_id,
                    }
                ],
                edit_article,
            ),
            put_buttons(
                [{"label": "Удалить", "color": "danger", "value": article_id}],
                delete_article,
            ),
        ],
    )
    put_markdown(f"## {article['title']}")
    put_text(f"🕒 Создано: {created}")
    put_html("<hr>")
    put_markdown(article["content"])
    put_html("<hr>")
    show_comments(article_id)


def create_article():
    clear()
    put_markdown("## 🆕 Создание новой статьи")
    data = input_group(
        "Введите данные статьи",
        [
            input("Заголовок", name="title", placeholder="Введите заголовок"),
            textarea(
                "Содержание",
                name="content",
                placeholder="Введите текст статьи",
                rows=10,
            ),
        ],
        cancelable=True,
    )
    if data is None:
        main()
        return
    action = actions(
        label="Сохранить статью?",
        buttons=[
            {"label": "✅ Да", "value": "save", "color": "success"},
            {"label": "❌ Отмена", "value": "cancel"},
        ],
    )

    if action == "save":
        api.create_article(data["title"], data["content"])
        put_text("✅ Статья успешно создана.")
        main()
    else:
        put_text("🚫 Создание отменено.")
        main()


def main():
    clear()
    put_markdown("# 📰 Список статей")
    put_buttons(
        [
            {
                "label": "➕ Создать статью",
                "color": "success",
                "value": True,
            }
        ],
        [create_article],
    )
    articles = api.get_articles()
    if not articles:
        put_text("Статей пока нет.")
        return

    buttons = [
        {
            "label": f"{a['title']} ({convert_dt(a['created_at'])})",
            "value": a["id"],
        }
        for a in articles
    ]
    put_column([put_buttons([button], show_article) for button in buttons])


if __name__ == "__main__":
    start_server(main)
