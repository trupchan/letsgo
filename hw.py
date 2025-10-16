
import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_text = ft.Text("Hello world")
    name_input = ft.TextField(label="Введите имя:")

    def on_button_click(_):
        name = name_input.value.strip()
        if name:
            h = datetime.now().hour
            g = ("Доброй ночи", "Доброе утро", "Добрый день", "Добрый вечер")[
                0 if h < 6 else 1 if h < 12 else 2 if h < 18 else 3
            ]
            greeting_text.value = f"{g}, {name}!"
            name_input.value = ""
        else:
            greeting_text.value = 'Пожалуйста введите имя'
        page.update()

    name_button = ft.ElevatedButton('SEND', icon=ft.Icons.SEND, on_click=on_button_click)
    page.add(greeting_text, name_input, name_button)

ft.app(target=main)
