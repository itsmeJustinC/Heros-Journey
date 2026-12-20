from common import *

class TitleScreen(Screen):
    CSS = """
    TitleScreen {
        align: center middle
    }
    #title-frame {
        width: 50;
        height: auto;
        border: double green;
        padding-top: 1;
        padding-left: 2;
        padding-right: 2;
        padding-bottom: 2;
        align: center middle;
    }
    #game-title {
        text-align: center;
        margin-bottom: 1;
    }
    Button {
        width: 100%;
        margin-top: 1;
    }
    """

    # *&^%*&^%*&^%*&^%*&^%*&^%*&^%*&^%*&^%*&^%*&^%*&^%
    # Ask Andrew
    # Do we want Bindings?????
    # BINDINGS = [
    #     Binding("1", "start_game", "Start", show=False),
    #     Binding("enter", "start_game", "Start", show=False),
    #     Binding("q", "quit_game", "Quit", show=False),
    # ]

    def compose(self) -> ComposeResult:
        with Vertical(id="title-frame"):
            yield Static("[bold green] HERO'S JOURNEY[/]", id="game-title")
            yield Button("Start New Game", id="start", variant="success")
            yield Button("Quit", id="quit", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "start":
            self.action_start_game()
        elif event.button.id == "quit":
            self.action_quit_game()
        
    def action_start_game(self) -> None:
        self.app.go_select_name()

    def action_quit_game(self) -> None:
        self.app.exit()