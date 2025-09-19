from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.metrics import dp
import traceback

# Размер окна для ПК, на телефоне игнорируется
Window.size = (500, 700)
Window.clearcolor = (0.12, 0.12, 0.12, 1)  # тёмный фон

class CalculatorApp(App):
    def build(self):
        self.title = "Калькулятор ставок (Dark Theme)"

        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10))

        # Поля ввода в тёмной теме
        input_bg = (0.2, 0.2, 0.2, 1)
        input_text_color = (1, 1, 1, 1)

        self.k1_input = TextInput(hint_text="Коэффициент исхода 1", multiline=False,
                                  input_filter='float', size_hint_y=None, height=dp(40),
                                  padding=(dp(10), dp(10)), background_normal='', background_color=input_bg,
                                  foreground_color=input_text_color)
        self.k2_input = TextInput(hint_text="Коэффициент исхода 2", multiline=False,
                                  input_filter='float', size_hint_y=None, height=dp(40),
                                  padding=(dp(10), dp(10)), background_normal='', background_color=input_bg,
                                  foreground_color=input_text_color)
        self.k3_input = TextInput(hint_text="Коэффициент исхода 3 (необязательно)", multiline=False,
                                  input_filter='float', size_hint_y=None, height=dp(40),
                                  padding=(dp(10), dp(10)), background_normal='', background_color=input_bg,
                                  foreground_color=input_text_color)
        self.bet_input = TextInput(hint_text="Сумма ставки", multiline=False,
                                   input_filter='float', size_hint_y=None, height=dp(40),
                                   padding=(dp(10), dp(10)), background_normal='', background_color=input_bg,
                                   foreground_color=input_text_color)

        # Кнопка расчета
        calc_button = Button(text="Рассчитать", size_hint_y=None, height=dp(50),
                             background_color=(0.25, 0.6, 0.9, 1), color=(1,1,1,1), bold=True)

        calc_button.bind(on_press=self.calculate)

        # Результат в ScrollView с темным фоном
        self.result_label = Label(text="", size_hint_y=None, markup=True)
        self.result_label.bind(texture_size=self.result_label.setter('size'))
        
        
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.result_label)

        # Добавляем все в layout
        layout.add_widget(self.k1_input)
        layout.add_widget(self.k2_input)
        layout.add_widget(self.k3_input)
        layout.add_widget(self.bet_input)
        layout.add_widget(calc_button)
        layout.add_widget(scroll)

        return layout

    def calculate(self, instance):
        try:
            k1 = float(self.k1_input.text.strip())
            k2 = float(self.k2_input.text.strip())
            k3_text = self.k3_input.text.strip()
            bet_sum = float(self.bet_input.text.strip())

            if k1 <= 0 or k2 <= 0 or bet_sum <= 0:
                raise ValueError("Коэффициенты и сумма должны быть > 0")

            k3 = float(k3_text) if k3_text != "" else None
            if k3 is not None and k3 <= 0:
                raise ValueError("Коэффициент 3 должен быть > 0")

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

                result = (
                    f"[b]Ставки:[/b]\n"
                    f"  Исход 1: {bet1:.2f} руб\n"
                    f"  Исход 2: {bet2:.2f} руб\n\n"
                    f"[b]Выигрыши и чистая прибыль:[/b]\n"
                    f"  Выигрыш 1: {win1:.2f} руб  ->  Чистая прибыль: {win1 - bet_sum:.2f} руб\n"
                    f"  Выигрыш 2: {win2:.2f} руб  ->  Чистая прибыль: {win2 - bet_sum:.2f} руб\n\n"
                    f"[b]Гарантированный возврат (минимум):[/b] {guaranteed_return:.2f} руб\n"
                    f"[b]Гарантированная чистая прибыль:[/b] {profit_value:.2f} руб\n"
                    f"[b]Процент прибыли:[/b] {profit_percent:.2f}%\n"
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
                    f"[b]Ставки:[/b]\n"
                    f"  Исход 1: {bet1:.2f} руб\n"
                    f"  Исход 2: {bet2:.2f} руб\n"
                    f"  Исход 3: {bet3:.2f} руб\n\n"
                    f"[b]Выигрыши и чистая прибыль:[/b]\n"
                    f"  Выигрыш 1: {win1:.2f} руб  ->  Чистая прибыль: {win1 - bet_sum:.2f} руб\n"
                    f"  Выигрыш 2: {win2:.2f} руб  ->  Чистая прибыль: {win2 - bet_sum:.2f} руб\n"
                    f"  Выигрыш 3: {win3:.2f} руб  ->  Чистая прибыль: {win3 - bet_sum:.2f} руб\n\n"
                    f"[b]Гарантированный возврат (минимум):[/b] {guaranteed_return:.2f} руб\n"
                    f"[b]Гарантированная чистая прибыль:[/b] {profit_value:.2f} руб\n"
                    f"[b]Процент прибыли:[/b] {profit_percent:.2f}%\n"
                )

            # Вывод
            self.result_label.text = f"[color=eeeeee]{result}[/color]"

            with open("debug_output.txt", "w", encoding="utf-8") as f:
                f.write(result)

        except Exception as e:
            traceback.print_exc()
            self.result_label.text = f"[color=ff5555]Ошибка: {e}[/color]"

if __name__ == "__main__":
    CalculatorApp().run()
