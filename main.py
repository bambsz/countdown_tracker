from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from countdown import calculate, day_word

BACKGROUND = (0.055, 0.075, 0.12, 1)
SURFACE = (0.10, 0.14, 0.21, 1)
TEXT = (0.92, 0.95, 0.99, 1)
MUTED = (0.67, 0.74, 0.83, 1)


class Tile(BoxLayout):
    def __init__(self, caption, accent, **kwargs):
        super().__init__(orientation="vertical", padding=dp(12),
                         spacing=dp(2), **kwargs)
        with self.canvas.before:
            Color(*SURFACE)
            self.background = RoundedRectangle(radius=[dp(20)])
        self.bind(pos=self._resize, size=self._resize)

        self.caption = Label(text=caption, font_size=sp(17), color=MUTED,
                             size_hint_y=0.28)
        self.value = Label(text="", bold=True, color=accent, size_hint_y=0.72)
        self.add_widget(self.caption)
        self.add_widget(self.value)

    def _resize(self, *_):
        self.background.pos = self.pos
        self.background.size = self.size
        # Fit both narrow screens and shorter desktop windows.
        if hasattr(self, "value"):
            self.value.font_size = min(sp(58), self.width * 0.15,
                                       self.height * 0.34)
            self.caption.font_size = min(sp(18), self.height * 0.16,
                                         self.width * 0.07)


class MayCountdownApp(App):
    title = "4 maja 2027"

    def build(self):
        Window.clearcolor = BACKGROUND
        root = BoxLayout(orientation="vertical", padding=dp(20),
                         spacing=dp(14))
        header = Label(text="4 maja 2027", color=TEXT, bold=True,
                       font_size=sp(26), size_hint_y=None, height=dp(50))
        root.add_widget(header)

        self.days = Tile("Dni", (0.44, 0.92, 0.83, 1))
        self.weeks = Tile("Tygodnie", (0.60, 0.75, 1, 1))
        self.workdays = Tile("Dni robocze", (0.98, 0.78, 0.44, 1))
        for tile in (self.days, self.weeks, self.workdays):
            root.add_widget(tile)
        self.refresh()
        self._event = Clock.schedule_interval(self.refresh, 30)
        return root

    def refresh(self, *_):
        remaining = calculate()
        self.days.value.text = str(remaining.days)
        self.weeks.value.text = str(remaining.weeks)
        self.weeks.caption.text = (
            f"Tygodnie  +  {remaining.extra_days} {day_word(remaining.extra_days)}"
            if remaining.extra_days else "Tygodnie"
        )
        self.workdays.value.text = str(remaining.working_days)

    def on_pause(self):
        return True

    def on_resume(self):
        self.refresh()

    def on_stop(self):
        if hasattr(self, "_event"):
            self._event.cancel()


if __name__ == "__main__":
    MayCountdownApp().run()
