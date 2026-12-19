from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.screen import Screen, ModalScreen
from textual.containers import Vertical, Horizontal
from textual.widgets import Header, Footer, Static, Button, RichLog


# 1. TITLE SCREEN
class TitleScreen(Screen):
    CSS = """
    TitleScreen {
        align: center middle;
    }
    #title-box {
        width: 50;
        height: auto;
        border: double yellow;
        padding: 2;
        align: center middle;
    }
    #logo {
        text-align: center;
        margin-bottom: 1;
    }
    Button {
        width: 100%;
        margin-top: 1;
    }
    """

    BINDINGS = [
        Binding("1", "start_game", "Start", show=False),
        Binding("enter", "start_game", "Start", show=False),
        Binding("q", "quit_game", "Quit", show=False),
    ]

    def compose(self) -> ComposeResult:
        with Vertical(id="title-box"):
            yield Static("[bold yellow]⚔️  HERO'S JOURNEY  ⚔️[/]\nA Textual TUI RPG", id="logo")
            yield Button("1. Start New Game", id="start", variant="success")
            yield Button("Quit (Q)", id="quit", variant="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "start":
            self.action_start_game()
        elif event.button.id == "quit":
            self.action_quit_game()

    def action_start_game(self) -> None:
        self.app.switch_screen(GameScreen())

    def action_quit_game(self) -> None:
        self.app.exit()


# 2. INVENTORY SCREEN (Dimmed Overlay Popup)
class InventoryScreen(ModalScreen):
    CSS = """
    InventoryScreen {
        align: center middle;
        background: rgba(0, 0, 0, 0.65);
    }
    #inv-box {
        width: 50;
        height: auto;
        background: $surface;
        border: solid cyan;
        padding: 1 2;
    }
    Button {
        width: 100%;
        margin-top: 1;
    }
    """

    BINDINGS = [
        Binding("escape", "close_inventory", "Close"),
        Binding("i", "close_inventory", "Close", show=False),
        Binding("1", "use_potion", "Use Potion", show=False),
    ]

    def compose(self) -> ComposeResult:
        with Vertical(id="inv-box"):
            yield Static("[bold cyan]🎒 INVENTORY[/]\n")
            yield Static(id="inv-list")
            yield Button("1. Use Health Potion (+12 HP)", id="use-potion", variant="success")
            yield Button("Back to Adventure (Esc)", id="close", variant="primary")

    def on_mount(self) -> None:
        self.update_items()

    def update_items(self) -> None:
        p = self.app.player
        items_text = "\n".join(f"• {item}" for item in p["items"]) or "Empty"
        self.query_one("#inv-list", Static).update(
            f"HP: [bold green]{p['hp']}/{p['max_hp']}[/]\n"
            f"Potions: [bold cyan]{p['potions']}[/]\n\n"
            f"[bold]Equipment & Loot:[/]\n{items_text}"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "use-potion":
            self.action_use_potion()
        elif event.button.id == "close":
            self.action_close_inventory()

    def action_use_potion(self) -> None:
        p = self.app.player
        if p["potions"] > 0 and p["hp"] < p["max_hp"]:
            p["potions"] -= 1
            p["hp"] = min(p["max_hp"], p["hp"] + 12)
            self.update_items()

    def action_close_inventory(self) -> None:
        self.app.pop_screen()


# 3. MAIN GAME SCREEN
class GameScreen(Screen):
    CSS = """
    GameScreen {
        layout: vertical;
        padding: 1;
    }
    #stats {
        height: 3;
        border: solid green;
        content-align: center middle;
    }
    #scene {
        height: 5;
        border: solid cyan;
        padding: 1;
    }
    #log {
        height: 1fr;
        border: solid yellow;
        padding: 1;
    }
    #buttons {
        height: auto;
        layout: horizontal;
        margin-top: 1;
    }
    Button {
        margin-right: 1;
        width: 1fr;
    }
    """

    BINDINGS = [
        Binding("i", "open_inventory", "Inventory"),
        Binding("1", "choose('explore')", "Explore", show=False),
        Binding("2", "choose('inventory')", "Inventory", show=False),
        Binding("3", "choose('menu')", "Title Menu", show=False),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Static(id="stats")
        yield Static("You stand at a misty crossroads.", id="scene")
        yield RichLog(id="log", markup=True)
        with Horizontal(id="buttons"):
            yield Button("1. Explore Cave", id="explore", variant="primary")
            yield Button("2. Inventory (I)", id="inventory", variant="warning")
            yield Button("3. Title Menu", id="menu")
        yield Footer()

    def on_mount(self) -> None:
        self.refresh_stats()
        self.query_one("#log", RichLog).write("Welcome, Hero! Click an action or press 1, 2, 3, or I.")

    def on_screen_resume(self) -> None:
        self.refresh_stats()

    def refresh_stats(self) -> None:
        p = self.app.player
        self.query_one("#stats", Static).update(
            f"[bold green]HP: {p['hp']}/{p['max_hp']}[/]   |   "
            f"[bold yellow]Gold: {p['gold']}[/]   |   "
            f"[bold cyan]Potions: {p['potions']}[/]"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        log = self.query_one("#log", RichLog)
        if event.button.id == "explore":
            self.app.player["hp"] = max(0, self.app.player["hp"] - 5)
            self.refresh_stats()
            log.write("You tripped on a trap in the cave and lost [bold red]5 HP[/]!")
        elif event.button.id == "inventory":
            self.action_open_inventory()
        elif event.button.id == "menu":
            self.app.switch_screen(TitleScreen())

    def action_open_inventory(self) -> None:
        self.app.push_screen(InventoryScreen())

    def action_choose(self, button_id: str) -> None:
        self.query_one(f"#{button_id}", Button).press()


# 4. MAIN APP
class HeroJourneyApp(App):
    TITLE = "Hero's Journey"

    def __init__(self):
        super().__init__()
        self.player = {
            "hp": 25,
            "max_hp": 30,
            "gold": 10,
            "potions": 2,
            "items": ["Rusty Shortsword", "Leather Tunic"],
        }

    def on_mount(self) -> None:
        self.push_screen(TitleScreen())


if __name__ == "__main__":
    HeroJourneyApp().run()
