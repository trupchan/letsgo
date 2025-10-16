import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_text = ft.Text("Hello world")

    
    greeting_history = []
    history_text = ft.Text("История приветствий:")
    
    def on_button_click(_):
        name = name_input.value.strip()
        print(name)

        if name:
            greeting_text.value = f"Hello {name}"
            name_input.value = ""

            timestamp = datetime.now().strftime("%H:%M:%S")
            greeting_history.append(f"{timestamp} {name}")
            history_text.value = "История приветсвий:\n" + "\n".join(greeting_history)
        else:
            print("user ничего не ввел") 
            greeting_text.value = 'Пожалуйста введите имя'
        page.update()

    
    def clear_history(_):
        greeting_history.clear()
        history_text.value = 'История приветствий'
        page.update()
    
    def clear_history(_):
        greeting_history.clear()
        history_text.value = 'История приветствий'
        page.update()

    def delete_last(_):
        if greeting_history:
            greeting_history.pop()
            if greeting_history:
                history_text.value = "История приветсвий:\n" + "\n".join(greeting_history)
            else:
                history_text.value = "История приветствий"
        else:
            history_text.value = "История пуста"
        page.update()

    name_input = ft.TextField(label="Введите имя:", on_submit=on_button_click, expand=True)
    name_button = ft.ElevatedButton('SEND', icon=ft.Icons.SEND, on_click=on_button_click)
    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    delete_last_button = ft.IconButton(icon=ft.Icons.BACKSPACE, on_click=delete_last)

    page.add(
        greeting_text,
        ft.Row(
            [name_input, name_button, clear_button, delete_last_button],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        ),
        history_text
    )

ft.app(target=main, view=ft.WEB_BROWSER)




