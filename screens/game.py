from common import *


class GameScreen(Screen):
    CSS_PATH = os.path.join(TCSS_PATH, "game.tcss")

    def compose(self) -> ComposeResult:
        with Horizontal(id="top-container"):
            player_hp = self.app.player.hp
            player_maxhp = self.app.player.max_hp
            health_ratio = player_hp / player_maxhp
            health_color = 'red'
            if health_ratio > 0.5:
                health_color = 'green'
            elif health_ratio > 0.25:
                health_color = 'yellow'

            stats = (
                f"[bold]HP:[/] [bold {health_color}]{self.app.player.hp}/{self.app.player.max_hp}[/]\n"
                f"[bold]HP:[/] [bold {health_color}]{self.app.player.hp}/{self.app.player.max_hp}[/]"
            )
            yield Static(stats, id="stats")