import tkinter as tk
from tkinter import messagebox, scrolledtext
import traceback

def calculate():
    try:
        k1 = float(entry_k1.get().strip())
        k2 = float(entry_k2.get().strip())
        k3_text = entry_k3.get().strip()
        bet_sum = float(entry_bet.get().strip())

        if k1 <= 0 or k2 <= 0 or bet_sum <= 0:
            raise ValueError("Коэффициенты и сумма должны быть > 0")

        k3 = float(k3_text) if k3_text != "" else None
        if k3 is not None and k3 <= 0:
            raise ValueError("Коэффициент 3 должен быть > 0")

        # --- формирование результата (как в твоём коде) ---
        inv1 = 1.0 / k1
        inv2 = 1.0 / k2

        if k3 is None:
            total_inv = inv1 + inv2
            bet1 = bet_sum * inv1 / total_inv
            bet2 = bet_sum * inv2 / total_inv
            win1 = bet1 * k1
            win2 = bet2 * k2

            guaranteed_return = min(win1, win2)
            profit_value = guaranteed_return - bet_sum
            profit_percent = (profit_value / bet_sum) * 100

            # тут две версии строки для проверки: с → и с ->
            result = (
                f"Ставки:\n"
                f"  Исход 1: {bet1:.2f} руб\n"
                f"  Исход 2: {bet2:.2f} руб\n\n"
                f"Выигрыши и чистая прибыль:\n"
                f"  Выигрыш 1: {win1:.2f} руб  ->  Чистая прибыль: {win1 - bet_sum:.2f} руб\n"
                f"  Выигрыш 2: {win2:.2f} руб  ->  Чистая прибыль: {win2 - bet_sum:.2f} руб\n\n"
                f"Гарантированный возврат (минимум): {guaranteed_return:.2f} руб\n"
                f"Гарантированная чистая прибыль: {profit_value:.2f} руб\n"
                f"Процент прибыли: {profit_percent:.2f}%\n"
            )
        else:
            inv3 = 1.0 / k3
            total_inv = inv1 + inv2 + inv3
            bet1 = bet_sum * inv1 / total_inv
            bet2 = bet_sum * inv2 / total_inv
            bet3 = bet_sum * inv3 / total_inv
            win1 = bet1 * k1
            win2 = bet2 * k2
            win3 = bet3 * k3

            guaranteed_return = min(win1, win2, win3)
            profit_value = guaranteed_return - bet_sum
            profit_percent = (profit_value / bet_sum) * 100

            result = (
                f"Ставки:\n"
                f"  Исход 1: {bet1:.2f} руб\n"
                f"  Исход 2: {bet2:.2f} руб\n"
                f"  Исход 3: {bet3:.2f} руб\n\n"
                f"Выигрыши и чистая прибыль:\n"
                f"  Выигрыш 1: {win1:.2f} руб  ->  Чистая прибыль: {win1 - bet_sum:.2f} руб\n"
                f"  Выигрыш 2: {win2:.2f} руб  ->  Чистая прибыль: {win2 - bet_sum:.2f} руб\n"
                f"  Выигрыш 3: {win3:.2f} руб  ->  Чистая прибыль: {win3 - bet_sum:.2f} руб\n\n"
                f"Гарантированный возврат (минимум): {guaranteed_return:.2f} руб\n"
                f"Гарантированная чистая прибыль: {profit_value:.2f} руб\n"
                f"Процент прибыли: {profit_percent:.2f}%\n"
            )

        # --- ДИАГНОСТИКА: печать в консоль, сохранение в файл, проверка подстрок ---
        print("=== repr(result) ===")
        print(repr(result))
        print("=== plain result ===")
        print(result)

        with open("debug_output.txt", "w", encoding="utf-8") as f:
            f.write(result)

        checks = [
            "Выигрыши и чистая прибыль",
            "Выигрыш 1:",
            "Выигрыш 2:",
            "Гарантированный возврат",
            "Гарантированная чистая прибыль"
        ]
        print("=== substring checks ===")
        for s in checks:
            print(f"{s!r} in result: {s in result}; index: {result.find(s)}")

        # --- вставляем в ScrolledText (чтобы ничего не отрезалось) ---
        result_box.config(state='normal')
        result_box.delete('1.0', tk.END)
        result_box.insert(tk.END, result)
        result_box.config(state='disabled')

        messagebox.showinfo("Готово", "Результат рассчитан и записан в debug_output.txt\nСмотри консоль для подробностей.")
    except Exception as e:
        traceback.print_exc()
        messagebox.showerror("Ошибка", f"{e}")

# ---- GUI ----
root = tk.Tk()
root.title("Диагностика вывода (запусти в терминале)")

frame = tk.Frame(root, padx=8, pady=8)
frame.pack(fill='both', expand=True)

tk.Label(frame, text="Коэффициент исхода 1:").grid(row=0, column=0, sticky='w')
entry_k1 = tk.Entry(frame, width=12); entry_k1.grid(row=0, column=1, sticky='w')
tk.Label(frame, text="Коэффициент исхода 2:").grid(row=1, column=0, sticky='w')
entry_k2 = tk.Entry(frame, width=12); entry_k2.grid(row=1, column=1, sticky='w')
tk.Label(frame, text="Коэффициент исхода 3 (необязательно):").grid(row=2, column=0, sticky='w')
entry_k3 = tk.Entry(frame, width=12); entry_k3.grid(row=2, column=1, sticky='w')
tk.Label(frame, text="Сумма ставки:").grid(row=3, column=0, sticky='w')
entry_bet = tk.Entry(frame, width=12); entry_bet.grid(row=3, column=1, sticky='w')

tk.Button(frame, text="Рассчитать", command=calculate).grid(row=4, column=0, columnspan=2, pady=6)

result_box = scrolledtext.ScrolledText(frame, width=70, height=14, wrap='word', state='disabled')
result_box.grid(row=5, column=0, columnspan=2, pady=6)

root.mainloop()
