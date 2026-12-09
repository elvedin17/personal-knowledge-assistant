const notesList = document.querySelector("#notes-list");
const noteForm = document.querySelector("#note-form");
const noteInput = document.querySelector("#note-content");
const searchInput = document.querySelector("#search-input");
const noteCount = document.querySelector("#note-count");
const statusMessage = document.querySelector("#status-message");

let notes = [];

async function loadNotes() {
    try {
        const response = await fetch("/notes");

        if (!response.ok) {
            throw new Error("Could not load notes.");
        }

        notes = await response.json();
        renderNotes();
        statusMessage.textContent = "";
    } catch (error) {
        statusMessage.textContent = "Could not connect to the API.";
    }
}

function renderNotes() {
    const searchTerm = searchInput.value.trim().toLowerCase();
    const filteredNotes = notes.filter((note) =>
        note.content.toLowerCase().includes(searchTerm)
    );

    notesList.replaceChildren();
    noteCount.textContent = `${notes.length} ${notes.length === 1 ? "note" : "notes"}`;

    if (filteredNotes.length === 0) {
        const emptyMessage = document.createElement("li");
        emptyMessage.className = "empty-state";
        emptyMessage.textContent = notes.length === 0
            ? "No notes yet. Add your first note above."
            : "No notes match your search.";
        notesList.append(emptyMessage);
        return;
    }

    for (const note of filteredNotes) {
        const item = document.createElement("li");
        item.className = "note-card";

        const content = document.createElement("p");
        content.className = "note-content";
        content.textContent = note.content;

        const deleteButton = document.createElement("button");
        deleteButton.className = "delete-button";
        deleteButton.type = "button";
        deleteButton.textContent = "Delete";
        deleteButton.addEventListener("click", () => deleteNote(note.id));

        item.append(content, deleteButton);
        notesList.append(item);
    }
}

noteForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const content = noteInput.value.trim();

    if (!content) {
        statusMessage.textContent = "Please enter a note first.";
        return;
    }

    try {
        const response = await fetch("/notes", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ content }),
        });

        if (!response.ok) {
            throw new Error("Could not add note.");
        }

        noteInput.value = "";
        statusMessage.textContent = "";
        await loadNotes();
    } catch (error) {
        statusMessage.textContent = "Could not add the note.";
    }
});

async function deleteNote(noteId) {
    try {
        const response = await fetch(`/notes/${noteId}`, {
            method: "DELETE",
        });

        if (!response.ok) {
            throw new Error("Could not delete note.");
        }

        statusMessage.textContent = "";
        await loadNotes();
    } catch (error) {
        statusMessage.textContent = "Could not delete the note.";
    }
}

searchInput.addEventListener("input", renderNotes);

loadNotes();