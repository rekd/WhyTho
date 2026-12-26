import time
from rich.console import Console
from rich.panel import Panel

console = Console()

with console.status("[cyan]Checking server status...[/cyan]"):
    time.sleep(2)  # pretend this is an API call

body = (
    "[bold red]Status[/bold red]\n"
    "Server is offline.\n\n"
    "[bold green]Fix[/bold green]\n"
    "[bold]systemctl restart nginx[/bold]"
)

console.print(Panel(body, title="monitor", border_style="cyan", padding=(1, 2)))