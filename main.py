
from calculator import calculator
from simulator import SilentExecutionSimulator

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.align import Align
from rich.text import Text
from rich.rule import Rule

console = Console()


def show_header():
    console.clear()

    title = Text()
    title.append("SILENT ", style="bold cyan")
    title.append("EXECUTION", style="bold white")

    subtitle = Text(
        "CYBERSECURITY SIMULATION PLATFORM",
        style="dim white"
    )

    console.print()
    console.print(
        Panel(
            Align.center(
                Text.assemble(title, "\n", subtitle)
            ),
            border_style="cyan",
            padding=(1, 4)
        )
    )


def show_menu():
    table = Table(
        title="SOC CONTROL CENTER",
        border_style="cyan",
        header_style="bold cyan",
        show_lines=True
    )

    table.add_column("OPTION", justify="center", style="bold white", width=10)
    table.add_column("MODULE", style="white")
    table.add_column("DESCRIPTION", style="dim")

    table.add_row("1", "Calculator", "Open the calculator and launch simulations")
    table.add_row("2", "Scenario 01", "Run simulation with complete profile")
    table.add_row("3", "Scenario 02", "Run simulation without cookies")
    table.add_row("4", "Validation Test", "Test repeated file blocking")
    table.add_row("0", "Exit", "Close the application")

    console.print()
    console.print(table)
    console.print()


def main_menu():

    while True:
        show_header()
        show_menu()

        choice = console.input(
            "[bold cyan]SOC >> Select an option: [/bold cyan]"
        )

        if choice == "1":
            console.print(Rule("[cyan]CALCULATOR MODULE[/cyan]"))

            simulator = SilentExecutionSimulator()
            calculator(simulator)

            console.input(
                "\n[dim]Press Enter to return to the SOC menu...[/dim]"
            )

        elif choice == "2":
            console.print(Rule("[cyan]SCENARIO 01[/cyan]"))

            simulator = SilentExecutionSimulator()
            simulator.run_simulation(1)

            console.input(
                "\n[dim]Press Enter to return to the SOC menu...[/dim]"
            )

        elif choice == "3":
            console.print(Rule("[cyan]SCENARIO 02[/cyan]"))

            simulator = SilentExecutionSimulator()
            simulator.run_simulation(2)

            console.input(
                "\n[dim]Press Enter to return to the SOC menu...[/dim]"
            )

        elif choice == "4":
            console.print(Rule("[cyan]VALIDATION TEST[/cyan]"))

            simulator = SilentExecutionSimulator()
            simulator.run_validation_scenario()

            console.input(
                "\n[dim]Press Enter to return to the SOC menu...[/dim]"
            )

        elif choice == "0":
            console.print(
                Panel(
                    Align.center(
                        "[bold cyan]SILENT EXECUTION[/bold cyan]\n"
                        "[white]Simulation terminated successfully.[/white]\n"
                        "[dim]Thank you for using the platform.[/dim]"
                    ),
                    border_style="cyan"
                )
            )
            break

        else:
            console.print(
                "[bold red]Invalid option. Please try again.[/bold red]"
            )
            console.input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_menu()
