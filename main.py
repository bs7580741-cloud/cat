from pathlib import Path
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivy.core.window import Window
from kivy.properties import NumericProperty, StringProperty
from kivy.lang import Builder
import json

BASE = Path(__file__).resolve().parent
SAVE_FILE = BASE/'save.json'

class HomeScreen(MDScreen):
    pass

class ShopScreen(MDScreen):
    pass

class GameScreen(MDScreen):
    pass

class CatApp(MDApp):
    pet_name = StringProperty('Murka')
    coins = NumericProperty(0)
    happiness = NumericProperty(100)
    energy = NumericProperty(70)
    fullness = NumericProperty(60)
    message = StringProperty('Мяу! Погладь мене!')
    pet_source = StringProperty(
        str(BASE / 'assets' / 'cat.png')
    )
    def save_data(self):
        data = {
            'name': self.pet_name,
            'coins': self.coins,
            'happiness': self.happiness,
            'energy': self.energy,
            'fullness': self.fullness,
        }

        SAVE_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

    def load_data(self):
        if not SAVE_FILE.exists():
            return
        try:
            data = json.loads(SAVE_FILE.read_text(encoding='utf-8'))
        except:
            print('Error while load saved data')
            return

        self.pet_name = data['name']
        self.coins = data['coins']
        self.happiness = data['happiness']
        self.fullness = data['fullness']
        self.energy = data['energy']

    def on_start(self):
        self.load_data()

    def on_stop(self):
        self.save_data()

    def build(self):
        self.title = 'My Pet App'
        self.theme_cls.primary_palette = 'Green'
        self.theme_cls.primary_hue = '800'
        self.theme_cls.theme_style = 'Light'
        self.theme_cls.material_style = 'M3'
        

    def earn_coin(self):
        """Функція для мінігри-клікера"""
        self.coins += 1
        self.happiness = min(100, self.happiness + 1)
        self.message = "Мур! Дякую за гру! +1 монета "

    def on_switch_tabs(self, bar, item, icon, text):
        screens = {
            'Дім': 'home',
            'Магазин': 'shop',
            'Гра': 'game'
        }
        self.root.ids.screens.current = screens[text]

if __name__ == "__main__":
    Window.size = (300, 600)
    app = CatApp()
    app.run()