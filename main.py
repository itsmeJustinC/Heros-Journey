from common import *
from screens import TitleScreen, SelectNameScreen, GameScreen
from state import PlayerState

debug = False

class HeroJourneyApp(App):
    TITLE = "Hero's Journey"

    def __init__(self):
        super().__init__()
        self.player = PlayerState()

    def on_mount(self) -> None:
        if debug:
            self.push_screen(GameScreen())
        else:
            self.push_screen(TitleScreen())

    def start_game(self) -> None:
        self.switch_screen(GameScreen())

    def go_select_name(self) -> None:
        self.switch_screen(SelectNameScreen())

if __name__ == "__main__":
    HeroJourneyApp().run()