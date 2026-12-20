from common import *

class SelectNameScreen(Screen):
    CSS_PATH = os.path.join(TCSS_PATH, "selectname.tcss")

    def compose(self) -> ComposeResult:
        yield Input(placeholder="Hero Name")
        yield Button("Submit Name", id="submit-name")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == 'submit-name':
            self.action_enter_game()

    def action_enter_game(self) -> None:
        self.app.start_game()