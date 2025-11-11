import click
from datetime import datetime

PRIORITIES = {
    "c": "Crucial",
    "h": "High",
    "m": "Medium",
    "l": "Low",
    "o": "Optional"
}


@click.command()
@click.option("--name", prompt="Enter your name", help="Enter the user name")
def hi(name):
    """Simple greeting command"""
    click.echo(f'Hi, {name}!')


@click.command()
@click.argument("priority", type=click.Choice(list(PRIORITIES.keys())), default="m")
@click.argument("todofile", type=click.Path(exists=False), required=False)
@click.option("-n", "--name", prompt="Enter todo name", help="The name of the todo item")
@click.option("-d", "--description", prompt="Enter todo description", help="Description for the todo item")
def add_todo(name, description, priority, todofile):
    """Add a todo item to a todo file"""
    filename = todofile if todofile else "mytodo.txt"

    try:
        with open(filename, "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {name}: {description} [Priority: {PRIORITIES[priority]}]\n")

        click.echo(click.style(f"✓ Todo '{name}' added successfully to {filename}", fg="green"))

    except Exception as e:
        click.echo(click.style(f"✗ Error in add_todo: {e}", fg="red"))


@click.command()
@click.argument("priority", type=click.Choice(list(PRIORITIES.keys())), required=False)
@click.argument("todofile", type=click.Path(exists=False), required=False)
def list_todo(priority, todofile):
    """Show the items from todo file"""
    filename = todofile if todofile else "mytodo.txt"

    try:
        with open(filename, "r") as f:
            todo_list = f.read().splitlines()

        if not todo_list:
            click.echo("No todos found!")
            return

        if priority is None:
            # Show all todos
            click.echo(click.style(f"=== ALL TODOS ({len(todo_list)} items) ===", fg="blue"))
            for idx, todo in enumerate(todo_list):
                click.echo(f"{idx}: {todo}")
        else:
            # Filter by priority
            filtered_todos = [todo for todo in todo_list if f"[Priority: {PRIORITIES[priority]}]" in todo]
            if filtered_todos:
                click.echo(
                    click.style(f"=== {PRIORITIES[priority].upper()} PRIORITY TODOS ({len(filtered_todos)} items) ===",
                                fg="yellow"))
                for idx, todo in enumerate(filtered_todos):
                    click.echo(f"{idx}: {todo}")
            else:
                click.echo(f"No todos with {PRIORITIES[priority]} priority found!")

    except FileNotFoundError:
        click.echo(click.style(f"✗ Todo file '{filename}' not found!", fg="red"))
    except Exception as e:
        click.echo(click.style(f"✗ Error in list_todo: {e}", fg="red"))


@click.command()
@click.argument("idx", type=int, required=True)
@click.argument("todofile", type=click.Path(exists=False), required=False)
def del_todo(idx, todofile):
    """Delete the item from todo file"""
    filename = todofile if todofile else "mytodo.txt"

    try:
        with open(filename, "r") as f:
            todo_list = f.read().splitlines()

        if idx < 0 or idx >= len(todo_list):
            click.echo(click.style(f"✗ Invalid index: {idx}. Available indices: 0-{len(todo_list) - 1}", fg="red"))
            return

        removed_todo = todo_list.pop(idx)

        with open(filename, "w") as f:
            f.write("\n".join(todo_list))
            if todo_list:  # Add newline only if there are remaining items
                f.write("\n")

        click.echo(click.style(f"✓ Removed todo: {removed_todo}", fg="green"))

    except FileNotFoundError:
        click.echo(click.style(f"✗ Todo file '{filename}' not found!", fg="red"))
    except Exception as e:
        click.echo(click.style(f"✗ Error in del_todo: {e}", fg="red"))


# Create a command group to handle multiple commands
@click.group()
def cli():
    """Simple Todo CLI Application"""
    pass


# Add commands to the group
cli.add_command(hi)
cli.add_command(add_todo)
cli.add_command(list_todo)
cli.add_command(del_todo)

if __name__ == '__main__':
    cli()