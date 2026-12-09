import json
from pathlib import Path

JSON_FILE = Path(__file__).with_name("KitKat_Versioned_Prompt_Library.json")


def load_library():
    """Load the prompt library from the JSON file."""
    with JSON_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def show_workflows(library):
    print("\\n" + library["project_title"])
    print("=" * len(library["project_title"]))
    for workflow in library["workflows"]:
        print(
            f'{workflow["workflow_number"]}. '
            f'{workflow["workflow_name"]}'
        )


def show_versions(workflow):
    print(f'\\nVersions for {workflow["workflow_name"]}:')
    for index, version in enumerate(workflow["versions"], start=1):
        print(f'{index}. {version["version"]}')


def show_prompt(workflow, version_number):
    version = workflow["versions"][version_number - 1]
    print(f'\\n{workflow["workflow_name"]} - {version["version"]}')
    print("-" * 60)
    print(version["prompt"])


def show_changelog(workflow):
    print(f'\\nChangelog: {workflow["workflow_name"]}')
    print("-" * 60)
    for entry in workflow["changelog"]:
        print(f'{entry["version"]}: {entry["improvement"]}')


def main():
    try:
        library = load_library()
    except FileNotFoundError:
        print("JSON file not found. Keep the JSON file beside this Python file.")
        return
    except json.JSONDecodeError as error:
        print(f"Could not read the JSON file: {error}")
        return

    while True:
        show_workflows(library)
        choice = input("\\nChoose a workflow number (1-5), or 0 to exit: ").strip()

        if choice == "0":
            print("Exiting the prompt library.")
            break

        if not choice.isdigit() or not 1 <= int(choice) <= len(library["workflows"]):
            print("Please enter a valid workflow number.")
            continue

        workflow = library["workflows"][int(choice) - 1]
        show_versions(workflow)

        version_choice = input("Choose a version (1-3), or press Enter to skip: ").strip()
        if version_choice:
            if version_choice.isdigit() and 1 <= int(version_choice) <= len(workflow["versions"]):
                show_prompt(workflow, int(version_choice))
            else:
                print("Invalid version choice.")

        changelog_choice = input("Show this workflow's changelog? (y/n): ").strip().lower()
        if changelog_choice == "y":
            show_changelog(workflow)

        again = input("\\nView another workflow? (y/n): ").strip().lower()
        if again != "y":
            print("Exiting the prompt library.")
            break


if __name__ == "__main__":
    main()
