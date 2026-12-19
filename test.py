import random
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

console = Console()

# Centralized game state
state = {
    "scene": "crossroads",
    "hp": 30,
    "max_hp": 30,
    "gold": 10,
    "potions": 2,
    "enemy": None,
    "log": "Your journey begins at a misty crossroads.",
}


def render_ui(title: str, description: str, choices: list[str]):
    console.clear()

    # 1. Top Status Bar
    status = Table.grid(expand=True)
    status.add_column(justify="left")
    status.add_column(justify="center")
    status.add_column(justify="right")
    status.add_row(
        f"[bold green]HP: {state['hp']}/{state['max_hp']}[/]",
        f"[bold yellow]Gold: {state['gold']}[/]",
        f"[bold cyan]Potions: {state['potions']}[/]",   
    )
    console.print(Panel(status, style="bright_black"))

    # 2. Recent Action Log
    if state["log"]:
        console.print(Panel(state["log"], title="Log", border_style="yellow"))

    # 3. Current Scene / Combat Description
    console.print(Panel(description, title=f"[bold white]{title}[/]", border_style="cyan"))

    # 4. Numbered Choice Menu
    menu_lines = [f"[bold cyan]{i}.[/] {text}" for i, text in enumerate(choices, start=1)]
    console.print(Panel("\n".join(menu_lines), title="Choose an action", border_style="green"))

    valid_keys = [str(i) for i in range(1, len(choices) + 1)]
    return Prompt.ask("Enter choice", choices=valid_keys)


def handle_crossroads():
    choice = render_ui(
        "Misty Crossroads",
        "A weathered signpost points toward a dark cave and a quiet village.",
        [
            "Enter the Dark Cave (Combat)",
            "Visit the Village Healer (5 Gold)",
            "Drink a Health Potion",
        ],
    )

    if choice == "1":
        state["enemy"] = {"name": "Cave Goblin", "hp": 18, "max_hp": 18, "dmg": (3, 6)}
        state["log"] = "A Cave Goblin leaps from the shadows!"
        state["scene"] = "combat"
    elif choice == "2":
        if state["gold"] >= 5:
            state["gold"] -= 5
            state["hp"] = state["max_hp"]
            state["log"] = "The healer restores you to full health."
        else:
            state["log"] = "[red]Not enough gold! You need 5 gold.[/]"
    elif choice == "3":
        use_potion()


def handle_combat():
    enemy = state["enemy"]
    choice = render_ui(
        f"Battle: {enemy['name']}",
        f"[bold red]{enemy['name']}[/] — HP: [bold red]{enemy['hp']}/{enemy['max_hp']}[/]",
        [
            "Strike with Sword",
            "Drink Health Potion",
            "Flee to Crossroads",
        ],
    )

    if choice == "1":
        dmg = random.randint(5, 9)
        enemy["hp"] -= dmg
        state["log"] = f"You hit {enemy['name']} for [bold red]{dmg}[/] damage!"

        if enemy["hp"] <= 0:
            loot = random.randint(6, 12)
            state["gold"] += loot
            state["log"] += f"\n[bold green]{enemy['name']} defeated! Found {loot} gold.[/]"
            state["enemy"] = None
            state["scene"] = "crossroads"
            return
    elif choice == "2":
        if not use_potion():
            return
    elif choice == "3":
        state["log"] = "You escaped back to the crossroads!"
        state["enemy"] = None
        state["scene"] = "crossroads"
        return

    # Enemy counter-attack
    edmg = random.randint(*enemy["dmg"])
    state["hp"] -= edmg
    state["log"] += f"\n{enemy['name']} hits you for [bold red]{edmg}[/] damage!"


def use_potion() -> bool:
    if state["potions"] > 0:
        state["potions"] -= 1
        healed = min(12, state["max_hp"] - state["hp"])
        state["hp"] += healed
        state["log"] = f"You drank a potion and recovered [bold green]{healed} HP[/]."
        return True
    state["log"] = "[yellow]You have no potions left![/]"
    return False


# Scene router
SCENES = {
    "crossroads": handle_crossroads,
    "combat": handle_combat,
}

while state["hp"] > 0:
    SCENES[state["scene"]]()

console.print(Panel("[bold red]You have fallen. Game Over![/]", border_style="red"))
