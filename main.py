import random
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView

Window.clearcolor = (0.12, 0.07, 0.19, 1)

BG = (0.12, 0.07, 0.19, 1)
RED = (0.65, 0.12, 0.24, 1)
GOLD = (1, 0.75, 0.25, 1)
WHITE = (1, 0.94, 0.85, 1)

CHOICES = ["سنگ", "کاغذ", "قیچی"]
EMOJI = {"سنگ": "✊", "کاغذ": "✋", "قیچی": "✌"}


def winner(a, b):
    if a == b:
        return 0
    if (a, b) in [("سنگ", "قیچی"),
                  ("کاغذ", "سنگ"),
                  ("قیچی", "کاغذ")]:
        return 1
    return 2


class YaldaGame(App):
    def build(self):
        self.root_box = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10)
        )
        self.home()
        return self.root_box

    def clear(self):
        self.root_box.clear_widgets()

    def label(self, text, size=20, color=WHITE):
        return Label(
            text=text,
            font_size=dp(size),
            color=color,
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(55)
        )

    def button(self, text, callback, color=RED):
        b = Button(
            text=text,
            font_size=dp(18),
            background_normal="",
            background_color=color,
            color=WHITE,
            size_hint_y=None,
            height=dp(55)
        )
        b.bind(on_release=lambda *_: callback())
        return b

    def add_title(self):
        self.root_box.add_widget(
            self.label("🍉 شب‌بازی یلدایی 🍉", 27, GOLD)
        )

    def home(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label("یک بازی شاد برای شب یلدا ❤️", 17)
        )
        self.root_box.add_widget(
            self.button("🎮 بازی با کامپیوتر", self.computer_setup)
        )
        self.root_box.add_widget(
            self.button("👥 دو نفره", self.duo_setup)
        )
        self.root_box.add_widget(
            self.button("🏆 مسابقات تیمی", self.tournament_setup)
        )

    def choice_buttons(self, callback):
        grid = GridLayout(
            cols=3,
            spacing=dp(7),
            size_hint_y=None,
            height=dp(75)
        )
        for choice in CHOICES:
            grid.add_widget(
                self.button(
                    EMOJI[choice] + "\n" + choice,
                    lambda c=choice: callback(c),
                    (0.35, 0.16, 0.35, 1)
                )
            )
        return grid

    def computer_setup(self):
        self.clear()
        self.add_title()
        self.score = 0
        self.computer_score = 0
        self.round_computer()

    def round_computer(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(
                f"شما: {self.score}     کامپیوتر: {self.computer_score}"
            )
        )
        self.root_box.add_widget(
            self.label("انتخاب خودت رو انجام بده:")
        )
        self.root_box.add_widget(
            self.choice_buttons(self.play_computer)
        )
        self.root_box.add_widget(
            self.button("بازگشت به منو", self.home)
        )

    def play_computer(self, choice):
        computer = random.choice(CHOICES)
        result = winner(choice, computer)

        if result == 1:
            self.score += 1
            message = "آفرین! این دور رو بردی 🎉"
        elif result == 2:
            self.computer_score += 1
            message = "اشکالی نداره! دور بعدی رو می‌بری ❤️"
        else:
            message = "مساوی شد! دوباره تلاش کن."

        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"انتخاب شما: {EMOJI[choice]} {choice}")
        )
        self.root_box.add_widget(
            self.label(f"انتخاب کامپیوتر: {EMOJI[computer]} {computer}")
        )
        self.root_box.add_widget(self.label(message, 20, GOLD))
        self.root_box.add_widget(
            self.label(
                f"امتیاز شما: {self.score}  |  کامپیوتر: {self.computer_score}"
            )
        )

        if self.score >= 3 or self.computer_score >= 3:
            msg = "تو برنده شدی! 🏆" if self.score >= 3 else "کامپیوتر برنده شد!"
            self.root_box.add_widget(self.label(msg, 23, GOLD))
            self.root_box.add_widget(
                self.button("بازی دوباره", self.computer_setup)
            )
            self.root_box.add_widget(
                self.button("منوی اصلی", self.home)
            )
        else:
            self.root_box.add_widget(
                self.button("دور بعدی", self.round_computer)
            )

    def duo_setup(self):
        self.clear()
        self.add_title()
        self.p1 = TextInput(
            hint_text="نام بازیکن اول",
            multiline=False,
            size_hint_y=None,
            height=dp(50)
        )
        self.p2 = TextInput(
            hint_text="نام بازیکن دوم",
            multiline=False,
            size_hint_y=None,
            height=dp(50)
        )
        self.root_box.add_widget(self.p1)
        self.root_box.add_widget(self.p2)
        self.root_box.add_widget(
            self.label("بازی تا چند امتیاز باشد؟")
        )
        self.root_box.add_widget(
            self.button("۳ امتیاز", lambda: self.start_duo(3))
        )
        self.root_box.add_widget(
            self.button("۵ امتیاز", lambda: self.start_duo(5))
        )
        self.root_box.add_widget(
            self.button("بازگشت", self.home)
        )

    def start_duo(self, target):
        self.name1 = self.p1.text.strip() or "بازیکن اول"
        self.name2 = self.p2.text.strip() or "بازیکن دوم"
        self.target = target
        self.s1 = 0
        self.s2 = 0
        self.duo_round()

    def duo_round(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"{self.name1}: {self.s1}  |  {self.name2}: {self.s2}")
        )
        self.root_box.add_widget(
            self.label(f"نوبت {self.name1} است")
        )
        self.root_box.add_widget(
            self.label("انتخابت را انجام بده؛ نفر دوم نباید ببیند.")
        )
        self.root_box.add_widget(
            self.choice_buttons(self.duo_first)
        )
        self.root_box.add_widget(
            self.button("بازگشت", self.home)
        )

    def duo_first(self, choice):
        self.first_choice = choice
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label("انتخاب بازیکن اول ثبت شد! 🔒", 22, GOLD)
        )
        self.root_box.add_widget(
            self.label("گوشی را به بازیکن دوم بده.")
        )
        self.root_box.add_widget(
            self.button("ادامه برای بازیکن دوم", self.duo_second)
        )

    def duo_second(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"نوبت {self.name2} است")
        )
        self.root_box.add_widget(
            self.choice_buttons(self.duo_result)
        )

    def duo_result(self, choice):
        result = winner(self.first_choice, choice)
        if result == 1:
            self.s1 += 1
            msg = f"{self.name1} این دور را برد! 🎉"
        elif result == 2:
            self.s2 += 1
            msg = f"{self.name2} این دور را برد! 🎉"
        else:
            msg = "این دور مساوی شد!"

        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"{self.name1}: {EMOJI[self.first_choice]} {self.first_choice}")
        )
        self.root_box.add_widget(
            self.label(f"{self.name2}: {EMOJI[choice]} {choice}")
        )
        self.root_box.add_widget(self.label(msg, 21, GOLD))
        self.root_box.add_widget(
            self.label(f"{self.name1}: {self.s1}  |  {self.name2}: {self.s2}")
        )

        if self.s1 >= self.target or self.s2 >= self.target:
            champ = self.name1 if self.s1 >= self.target else self.name2
            self.root_box.add_widget(
                self.label(f"🏆 قهرمان: {champ} ❤️", 23, GOLD)
            )
            self.root_box.add_widget(
                self.button("بازی دوباره", self.duo_setup)
            )
            self.root_box.add_widget(
                self.button("منوی اصلی", self.home)
            )
        else:
            self.root_box.add_widget(
                self.button("دور بعدی", self.duo_round)
            )

    def tournament_setup(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label("تعداد تیم‌ها را انتخاب کن:")
        )
        self.root_box.add_widget(
            self.button("۲ تیم", lambda: self.team_names(2))
        )
        self.root_box.add_widget(
            self.button("۴ تیم", lambda: self.team_names(4))
        )
        self.root_box.add_widget(
            self.button("بازگشت", self.home)
        )

    def team_names(self, count):
        self.clear()
        self.add_title()
        self.team_count = count
        self.team_inputs = []
        for i in range(count):
            field = TextInput(
                hint_text=f"نام تیم {i+1}",
                multiline=False,
                size_hint_y=None,
                height=dp(48)
            )
            self.team_inputs.append(field)
            self.root_box.add_widget(field)

        self.root_box.add_widget(
            self.button("مرحله بعد", self.player_names)
        )
        self.root_box.add_widget(
            self.button("بازگشت", self.tournament_setup)
        )

    def player_names(self):
        self.teams = []
        self.team_scores = []
        self.player_inputs = []
        self.clear()
        self.add_title()

        for i in range(self.team_count):
            name = self.team_inputs[i].text.strip() or f"تیم {i+1}"
            self.teams.append({"name": name, "players": []})
            self.team_scores.append(0)

            self.root_box.add_widget(
                self.label(f"بازیکنان {name}", 18, GOLD)
            )
            for j in range(2, 6):
                field = TextInput(
                    hint_text=f"نام بازیکن {j-1} (اختیاری)",
                    multiline=False,
                    size_hint_y=None,
                    height=dp(42)
                )
                self.player_inputs.append((i, field))
                self.root_box.add_widget(field)

        self.root_box.add_widget(
            self.button("شروع مسابقات", self.save_players)
        )

    def save_players(self):
        for i, field in self.player_inputs:
            if field.text.strip():
                self.teams[i]["players"].append(field.text.strip())

        for team in self.teams:
            if len(team["players"]) < 2:
                self.clear()
                self.add_title()
                self.root_box.add_widget(
                    self.label("هر تیم باید حداقل دو بازیکن داشته باشد!", 18, GOLD)
                )
                self.root_box.add_widget(
                    self.button("بازگشت", self.tournament_setup)
                )
                return

        self.tournament_round()

    def tournament_round(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label("امتیاز تیم‌ها:")
        )
        for i, team in enumerate(self.teams):
            self.root_box.add_widget(
                self.label(f"{team['name']}: {self.team_scores[i]}")
            )

        self.a = random.randrange(self.team_count)
        self.b = random.choice([i for i in range(self.team_count) if i != self.a])
        self.player_a = random.choice(self.teams[self.a]["players"])
        self.player_b = random.choice(self.teams[self.b]["players"])

        self.root_box.add_widget(
            self.label(f"مسابقه: {self.teams[self.a]['name']} در برابر {self.teams[self.b]['name']}", 18, GOLD)
        )
        self.root_box.add_widget(
            self.label(f"بازیکن اول: {self.player_a}")
        )
        self.root_box.add_widget(
            self.button("شروع انتخاب بازیکن اول", self.tournament_first)
        )
        self.root_box.add_widget(
            self.button("منوی اصلی", self.home)
        )

    def tournament_first(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"نوبت {self.player_a} است")
        )
        self.root_box.add_widget(
            self.choice_buttons(self.tournament_second)
        )

    def tournament_second(self, choice):
        self.first_choice = choice
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label("انتخاب اول ثبت شد 🔒", 22, GOLD)
        )
        self.root_box.add_widget(
            self.label(f"حالا گوشی را به {self.player_b} بده.")
        )
        self.root_box.add_widget(
            self.button("ادامه", self.tournament_last)
        )

    def tournament_last(self):
        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"نوبت {self.player_b} است")
        )
        self.root_box.add_widget(
            self.choice_buttons(self.tournament_result)
        )

    def tournament_result(self, choice):
        result = winner(self.first_choice, choice)
        if result == 1:
            self.team_scores[self.a] += 1
            msg = f"{self.player_a} برنده شد!"
        elif result == 2:
            self.team_scores[self.b] += 1
            msg = f"{self.player_b} برنده شد!"
        else:
            msg = "مساوی شد!"

        self.clear()
        self.add_title()
        self.root_box.add_widget(
            self.label(f"{self.player_a}: {self.first_choice}")
        )
        self.root_box.add_widget(
            self.label(f"{self.player_b}: {choice}")
        )
        self.root_box.add_widget(self.label(msg, 20, GOLD))

        for i, team in enumerate(self.teams):
            self.root_box.add_widget(
                self.label(f"{team['name']}: {self.team_scores[i]}")
            )

        champ = None
        for i, score in enumerate(self.team_scores):
            if score >= 10:
                champ = self.teams[i]["name"]

        if champ:
            self.root_box.add_widget(
                self.label(f"🏆 قهرمان مسابقات: {champ} ❤️", 22, GOLD)
            )
            self.root_box.add_widget(
                self.button("شروع دوباره", self.tournament_setup)
            )
            self.root_box.add_widget(
                self.button("منوی اصلی", self.home)
            )
        else:
            self.root_box.add_widget(
                self.button("مسابقه بعدی", self.tournament_round)
            )


if __name__ == "__main__":
    YaldaGame().run()
