from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
import random

class Game(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.player_hp = 100
        self.boss_hp = 120
        self.title = Label(text="NINJA VS YAKA", font_size=40, size_hint_y=0.15)
        self.add_widget(self.title)
        chars = BoxLayout(orientation='horizontal', size_hint_y=0.35)
        self.player_char = Label(text="🥷", font_size=120)
        self.vs = Label(text="VS", font_size=40, color=(1,0,0,1))
        self.boss_char = Label(text="👹", font_size=120)
        chars.add_widget(self.player_char)
        chars.add_widget(self.vs)
        chars.add_widget(self.boss_char)
        self.add_widget(chars)
        self.info = Label(text="Uba: 100 HP    Boss: 120 HP", font_size=28, size_hint_y=0.1)
        self.msg = Label(text="Fight eka patan gamu!", font_size=24, size_hint_y=0.15)
        self.add_widget(self.info)
        self.add_widget(self.msg)
        btn1 = Button(text="PUNCH", font_size=30, background_color=(1,0,0,1))
        btn1.bind(on_press=self.punch)
        self.add_widget(btn1)
        btn2 = Button(text="KICK", font_size=30, background_color=(0,0,1,1))
        btn2.bind(on_press=self.kick)
        self.add_widget(btn2)
        btn3 = Button(text="HEAL", font_size=30, background_color=(0,1,0,1))
        btn3.bind(on_press=self.heal)
        self.add_widget(btn3)

    def reset_chars(self, dt):
        if self.boss_hp > 0:
            self.boss_char.text = "👹"
            self.boss_char.font_size = 120
        if self.player_hp > 0:
            self.player_char.text = "🥷"
            self.player_char.font_size = 120

    def update(self, text):
        self.msg.text = text
        self.info.text = f"Uba: {self.player_hp} HP    Boss: {self.boss_hp} HP"
        if self.boss_hp <= 0:
            self.boss_char.text = "💀"
            self.msg.text = "UBA DINNA! CHAMPION!"
        elif self.player_hp <= 0:
            self.player_char.text = "💀"
            self.msg.text = "UBA PARADUNA BAN!"
        Clock.schedule_once(self.reset_chars, 0.6)

    def boss_attack(self):
        if self.boss_hp > 0:
            dmg = random.randint(10, 25)
            self.player_hp -= dmg
            self.player_char.text = "😵"
            self.player_char.font_size = 90
            return f"\nBoss gahuwa! Ubata -{dmg}"
        return ""

    def punch(self, instance):
        if self.player_hp <= 0 or self.boss_hp <= 0:
            return
        dmg = random.randint(10, 20)
        self.boss_hp -= dmg
        self.boss_char.text = "💥"
        self.boss_char.font_size = 90
        self.update(f"Uba Punch gahuwa! Boss ta -{dmg}" + self.boss_attack())

    def kick(self, instance):
        if self.player_hp <= 0 or self.boss_hp <= 0:
            return
        dmg = random.randint(15, 30)
        self.boss_hp -= dmg
        self.boss_char.text = "😵"
        self.boss_char.font_size = 90
        self.update(f"Uba Kick gahuwa! Boss ta -{dmg}" + self.boss_attack())

    def heal(self, instance):
        if self.player_hp <= 0 or self.boss_hp <= 0:
            return
        self.player_hp += 20
        if self.player_hp > 100:
            self.player_hp = 100
        self.player_char.text = "❤️"
        self.update("Uba Heal una! +20" + self.boss_attack())

class MyApp(App):
    def build(self):
        return Game()

MyApp().run()
