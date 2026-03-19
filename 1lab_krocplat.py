import tkinter as tk
# Відповідає лише за дані та логіку
class ModelApp:
    def __init__(self):  # Конструктор класу моделі (ініціалізація)
        # Наповнення списку
        self.units = ["Міліметр", "Сантиметр", "Метр", "Кілометр", "Дюйм", "Фут", "Миля", "Дециметр"]
        self.counter = 0  # Встановлюємо початковий індекс 0

    def step_up(self):
        # Метод для переходу до наступного елемента
        self.counter += 1
        # Якщо індекс вийшов за межі списку
        if self.counter >= len(self.units):
            self.counter = 0  # Циклічно повертаємось на початок

    def step_down(self):
        # Метод для переходу до попереднього елемента
        self.counter -= 1  # Зменшуємо індекс на 1
        # Якщо індекс став меншим за нуль
        if self.counter < 0:
            self.counter = len(self.units) - 1  # Циклічно переходимо до останнього елемента

    def reset(self):
        # Метод для скидання на початкове значення (пункт 3.2)
        self.counter = 0

    def get_value(self):
        # Метод для отримання поточного тексту
        return self.units[self.counter]

    def get_index(self):
        # Метод для отримання поточного індексу (пункт 3.3)
        return self.counter
# VIEW (Вигляд/Представлення)
# Відповідає лише за відображення та інтерфейс
class ViewApp(tk.Frame):
    # Приймає master (головне вікно) та 3 функції для кнопок від Контролера
    def __init__(self, master, cmd_next, cmd_prev, cmd_reset):
        super().__init__(master)  # Ініціалізуємо батьківський клас tk.Frame
        self.pack(padx=20, pady=20)  # Розміщуємо фрейм у вікні з відступами

        # Створюємо мітку для відображення індексу (пункт 3.3)
        self.index_label = tk.Label(self, text="Індекс: 0", fg="green")
        self.index_label.pack(pady=5)  # Розміщуємо мітку у фреймі

        # Створюємо мітку для відображення самої одиниці вимірювання
        self.value_label = tk.Label(self, bg="white", text="", font=("Helvetica", 14), width=15)
        self.value_label.pack(pady=10)

        # Створюємо кнопку "Вперед"
        self.btn_next = tk.Button(self, text="Вперед ->", command=cmd_next)
        self.btn_next.pack(side=tk.RIGHT, padx=5)  # Розміщуємо праворуч

        # Створюємо кнопку "Назад"
        self.btn_prev = tk.Button(self, text="<- Назад", command=cmd_prev)
        self.btn_prev.pack(side=tk.LEFT, padx=5)  # Розміщуємо ліворуч

        # Створюємо кнопку "На початок"
        self.btn_reset = tk.Button(self, text="На початок", command=cmd_reset)
        self.btn_reset.pack(side=tk.BOTTOM, pady=10)  # Розміщуємо знизу

    def update_view(self, index, text):
        # Метод для оновлення тексту міток
        self.index_label.config(text=f"Поточний індекс: {index}")  # Оновлюємо текст індексу
        self.value_label.config(text=text)  # Оновлюємо текст значення

# CONTROLLER (Контролер)
# Керує потоком даних: обробляє події з View і оновлює Model, а потім оновлює View
class ControllerApp:
    def __init__(self, root):
        self.model = ModelApp()  # Створюємо екземпляр Моделі
        # Створюємо екземпляр Вигляду, передаємо йому посилання на методи-обробники кнопок
        self.view = ViewApp(root, self.on_next, self.on_prev, self.on_reset)
        self.update()  # Викликаємо первинне оновлення інтерфейсу

    def on_next(self):
        # Обробник натискання кнопки "Вперед"
        self.model.step_up()  # Кажемо моделі змінити стан (вперед)
        self.update()         # Оновлюємо інтерфейс новими даними

    def on_prev(self):
        # Обробник натискання кнопки "Назад"
        self.model.step_down() # Кажемо моделі змінити стан (назад)
        self.update()          # Оновлюємо інтерфейс

    def on_reset(self):
        # Обробник натискання кнопки "На початок"
        self.model.reset()     # Кажемо моделі скинути лічильник
        self.update()          # Оновлюємо інтерфейс

    def update(self):
        # Метод для синхронізації Вигляду з даними Моделі
        idx = self.model.get_index()    # Отримуємо актуальний індекс з моделі
        val = self.model.get_value()    # Отримуємо актуальне значення з моделі
        self.view.update_view(idx, val) # Передаємо ці дані у вигляд для відмальовки
# ЗАПУСК ПРОГРАМИ
if __name__ == "__main__":          # Перевіряємо, чи скрипт запускається напряму
    root = tk.Tk()                  # Створюємо головне вікно Tkinter
    root.title("Одиниці відстані (Варіант 10)") # Задаємо заголовок вікна
    app = ControllerApp(root)       # Створюємо Контролер
    root.mainloop()                 # Запускаємо головний цикл обробки подій вікна (щоб воно не закривалось)