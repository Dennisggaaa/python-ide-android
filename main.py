from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.clock import Clock

class MainApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        run_button = Button(text='Run')
        stop_button = Button(text='Stop')
        layout.add_widget(run_button)
        layout.add_widget(stop_button)

        return layout

if __name__ == '__main__':
    MainApp().run()