import sqlite3

DATABASE_FILE = "notes.db"


def get_connection():
    return sqlite3.connect(DATABASE_FILE)


def setup_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL
            )
        """)


def get_notes():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, content FROM notes ORDER BY id"
        ).fetchall()

    return rows


def add_note_to_database(content):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,)
        )


def delete_note_from_database(note_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )


def show_menu():
    print("\nWelcome to your Personal Knowledge Assistant Menu!")
    print("1. View your notes")
    print("2. Search for a note")
    print("3. Add a new note")
    print("4. Delete a note")
    print("5. View deleted notes")
    print("6. Exit")


def show_notes():
    notes = get_notes()

    if not notes:
        print("No notes available.")
    else:
        for number, (note_id, content) in enumerate(notes, start=1):
            print(f"{number}. {content}")


def add_note():
    content = input("Enter your new note: ")

    if content.strip() == "":
        print("Note cannot be empty. Please try again.")
    else:
        add_note_to_database(content)
        print("Note added successfully!")


def search_notes():
    keyword = input("Enter a keyword to search for: ").lower()
    notes = get_notes()
    found = False

    for note_id, content in notes:
        if keyword in content.lower():
            print(content)
            found = True

    if not found:
        print("No matching notes found.")


def delete_note(deleted_notes):
    notes = get_notes()

    if not notes:
        print("No notes available to delete.")
        return

    for number, (note_id, content) in enumerate(notes, start=1):
        print(f"{number}. {content}")

    try:
        number = int(input("Which note number do you want to delete? "))

        if number < 1 or number > len(notes):
            print("That note number does not exist.")
            return

        note_id, content = notes[number - 1]
        delete_note_from_database(note_id)
        deleted_notes.append(content)
        print(f"Deleted: {content}")

    except ValueError:
        print("Please enter a valid number.")


def view_deleted_notes(deleted_notes):
    if not deleted_notes:
        print("No deleted notes.")
    else:
        for number, content in enumerate(deleted_notes, start=1):
            print(f"{number}. {content}")


if __name__ == "__main__":
    setup_database()
    deleted_notes = []
    running = True

    while running:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            show_notes()

        elif choice == "2":
            search_notes()

        elif choice == "3":
            add_note()

        elif choice == "4":
            delete_note(deleted_notes)

        elif choice == "5":
            view_deleted_notes(deleted_notes)

        elif choice == "6":
            print("Exiting the program. Goodbye!")
            running = False

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")