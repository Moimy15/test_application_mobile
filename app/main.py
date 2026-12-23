import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

import random

kivy.require('2.0.0')

class GameView(BoxLayout):
    def __init__(self):
        super(GameView, self).__init__()
        self.random_value = random.randint(0, 1000)

    def check_number(self):
        if int(self.awser_input.text) == self.random_value:
            self.result_label.text = 'You win!'
            self.random_value = random.randint(0, 1000)
        elif int(self.awser_input.text) > self.random_value:
            self.result_label.text = 'Less'
        elif int(self.awser_input.text) < self.random_value:
            self.result_label.text = 'More'

class MainApp(App):
    def build(self):
        return GameView()

monApp = MainApp()
monApp.run()