from kivy.app import App
from kivy.uix.label import Label

class ZeroApp(App):
    def build(self):
        return Label(text="Earthlink Zero - Build OK")

if __name__ == "__main__":
    ZeroApp().run()
