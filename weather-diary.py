import tkinter as tk
from tkinter import messagebox, ttk
import json
import os


class WeatherDiary:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Diary")
        self.data_file = "weather_data.json"

        self.records = self.load_data()
        tk.Label(root, text="Дата (ДД.ММ.ГГГГ):").grid(row=0, column=0, padx=5, pady=5)
        self.entry_date = tk.Entry(root)
        self.entry_date.grid(row=0, column=1)

        tk.Label(root, text="Температура (°C):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_temp = tk.Entry(root)
        self.entry_temp.grid(row=1, column=1)

        tk.Label(root, text="Описание:").grid(row=2, column=0, padx=5, pady=5)
        self.entry_desc = tk.Entry(root)
        self.entry_desc.grid(row=2, column=1)

        self.var_precip = tk.BooleanVar()
        tk.Checkbutton(root, text="Осадки (есть/нет)", variable=self.var_precip).grid(row=3, columnspan=2)

        tk.Button(root, text="Добавить запись", command=self.add_record, bg="lightgreen").grid(row=4, column=0,
                                                                                               columnspan=2, pady=5,
                                                                                               sticky="we")
        tk.Label(root, text="Фильтр Дата:", fg="blue").grid(row=5, column=0)
        self.filter_date = tk.Entry(root)
        self.filter_date.grid(row=5, column=1)

        tk.Label(root, text="Фильтр Темп. (>=):", fg="blue").grid(row=6, column=0)
        self.filter_temp = tk.Entry(root)
        self.filter_temp.grid(row=6, column=1)

        tk.Button(root, text="Применить фильтры", command=self.update_table, bg="lightblue").grid(row=7, column=0,
                                                                                                  columnspan=2, pady=5,
                                                                                                  sticky="we")
        tk.Button(root, text="Сбросить", command=self.reset_filters).grid(row=8, column=0, columnspan=2, sticky="we")

        self.tree = ttk.Treeview(root, columns=("Date", "Temp", "Desc", "Precip"), show='headings')
        self.tree.heading("Date", text="Дата")
        self.tree.heading("Temp", text="Темп.")
        self.tree.heading("Desc", text="Описание")
        self.tree.heading("Precip", text="Осадки")
        self.tree.grid(row=9, column=0, columnspan=2, padx=10, pady=10)
        self.update_table()

    def load_data(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось прочитать файл: {e}")
                return []
        return []

    def save_data(self):
        """Сохранение данных в JSON файл"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.records, f, ensure_ascii=False, indent=4)

    def validate(self):
        if len(self.entry_date.get()) < 8:
            messagebox.showerror("Ошибка", "Введите корректную дату")
            return False
        try:
            float(self.entry_temp.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Температура должна быть числом")
            return False
        if not self.entry_desc.get().strip():
            messagebox.showerror("Ошибка", "Описание не может быть пустым")
            return False
        return True

    def add_record(self):
        if self.validate():
            new_rec = {
                "date": self.entry_date.get().strip(),
                "temp": float(self.entry_temp.get()),
                "desc": self.entry_desc.get().strip(),
                "precip": "Да" if self.var_precip.get() else "Нет"
            }
            self.records.append(new_rec)
            self.save_data()
            self.update_table()

            self.entry_date.delete(0, tk.END)
            self.entry_temp.delete(0, tk.END)
            self.entry_desc.delete(0, tk.END)

    def update_table(self):
        """Отображение данных с учетом фильтров"""
        for i in self.tree.get_children():
            self.tree.delete(i)

        f_date = self.filter_date.get().strip()
        f_temp = self.filter_temp.get().strip()

        for r in self.records:
            if f_date and f_date not in r['date']:
                continue
            if f_temp:
                try:
                    if r['temp'] < float(f_temp):
                        continue
                except:
                    pass

            self.tree.insert("", tk.END, values=(r['date'], r['temp'], r['desc'], r['precip']))

    def reset_filters(self):
        """Сброс полей фильтра и обновление таблицы"""
        self.filter_date.delete(0, tk.END)
        self.filter_temp.delete(0, tk.END)
        self.update_table()


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherDiary(root)
    root.mainloop()