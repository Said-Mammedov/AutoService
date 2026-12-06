import tkinter as tk
from tkinter import messagebox
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = "gemini-3.5-flash"



def ask_gemini(question):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Не найден API-ключ Gemini. Сначала настройте его."

    client = genai.Client(api_key=api_key)

    prompt = (
        "Ты AI-помощник приложения AutoService. "
        "Отвечай на русском языке простыми и понятными словами. "
        "Помогай пользователям разбираться в обслуживании автомобилей. "
        "Объясняй рекомендации механика и назначение деталей. "
        "Не выдавай предположения за точный диагноз. "
        "При серьёзных неисправностях рекомендуй обратиться к механику.\n\n"
        "Вопрос пользователя: "
        + question
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text



def open_ai_window(parent):

    ai_window = tk.Toplevel(parent)
    ai_window.title("AutoService - Gemini AI")
    ai_window.geometry("700x600")
    ai_window.configure(bg="black")

    tk.Label(
        ai_window,
        text="Gemini AI",
        font=("Arial", 25, "bold"),
        bg="black",
        fg="red"
    ).pack(pady=15)

    tk.Label(
        ai_window,
        text="Ваш помощник по обслуживанию автомобиля",
        font=("Arial", 12),
        bg="black",
        fg="white"
    ).pack(pady=5)


    chat = tk.Text(
        ai_window,
        width=75,
        height=23,
        font=("Arial", 11),
        bg="gray15",
        fg="white",
        wrap="word"
    )
    chat.pack(padx=15, pady=15)

    chat.insert(
        tk.END,
        "Gemini: Здравствуйте! Чем я могу помочь?\n\n"
    )

    chat.config(state="disabled")


    question_entry = tk.Entry(
        ai_window,
        font=("Arial", 12),
        width=55
    )
    question_entry.pack(pady=10)

    def send_question():

        question = question_entry.get().strip()

        if not question:
            messagebox.showwarning(
                "Ошибка",
                "Введите вопрос!"
            )
            return

        chat.config(state="normal")

        chat.insert(
            tk.END,
            "Вы: " + question + "\n\n"
        )

        chat.insert(
            tk.END,
            "Gemini: Подождите, готовлю ответ...\n\n"
        )

        chat.config(state="disabled")
        chat.see(tk.END)

        question_entry.delete(0, tk.END)
        ai_window.update()

        try:

            answer = ask_gemini(question)

        except Exception as error:

            answer = "Не удалось получить ответ. Проверьте API-ключ и подключение к интернету."

            print("Ошибка Gemini:", error)

        chat.config(state="normal")


        chat.delete("end-3l", "end-1l")

        chat.insert(
            tk.END,
            "Gemini: " + str(answer) + "\n\n"
        )

        chat.config(state="disabled")
        chat.see(tk.END)

    tk.Button(
        ai_window,
        text="Отправить вопрос",
        font=("Arial", 12, "bold"),
        bg="red",
        fg="white",
        width=22,
        command=send_question
    ).pack(pady=10)
