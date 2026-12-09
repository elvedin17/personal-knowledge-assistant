import main


def setup_test_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_notes.db"
    monkeypatch.setattr(main, "DATABASE_FILE", str(test_db))
    main.setup_database()


def test_setup_database_creates_notes_table(tmp_path, monkeypatch):
    setup_test_database(tmp_path, monkeypatch)

    with main.get_connection() as connection:
        result = connection.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='notes'"
        ).fetchone()

    assert result is not None


def test_add_and_get_note(tmp_path, monkeypatch):
    setup_test_database(tmp_path, monkeypatch)

    main.add_note_to_database("Test note")
    notes = main.get_notes()

    assert len(notes) == 1
    assert notes[0][1] == "Test note"


def test_delete_note(tmp_path, monkeypatch):
    setup_test_database(tmp_path, monkeypatch)

    main.add_note_to_database("Note to delete")
    note_id = main.get_notes()[0][0]

    main.delete_note_from_database(note_id)

    assert main.get_notes() == []