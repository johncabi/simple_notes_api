from flask import Flask, request, jsonify, make_response

app = Flask(__name__)
app.json.sort_keys = False

notes_db = []


@app.route("/")
@app.get("/notes/")
def get_notes():
    if not len(notes_db):
        return make_response(jsonify(message="notes is empty!"), 404)

    return make_response(jsonify(notes_db), 200)


@app.post("/notes")
def add_note():
    json_data = request.get_json(silent=True) or {}
    if json_data.get("id") is None:
        return make_response(jsonify(message="id is required"), 400)

    # Check for duplicate id
    for note in notes_db:
        if note.get("id") == json_data["id"]:
            return make_response(jsonify(message="id already taken!"), 409)

    new_note = {
        "id": json_data["id"],
        "title": json_data.get("title"),
        "content": json_data.get("content"),
    }
    notes_db.append(new_note)
    return make_response(jsonify(message="added note successfully!"), 201)


@app.get("/notes/<int:id>")
def get_note(id):
    for note in notes_db:
        if note.get("id") == id:
            return make_response(jsonify(note), 200)

    return make_response(jsonify(message="note not found!"), 404)


@app.put("/notes/<int:id>")
def update_note_full(id):
    json_data = request.get_json(silent=True) or {}
    for note in notes_db:
        if note.get("id") == id and (
            json_data.get("title") is not None and json_data.get("content") is not None
        ):
            note["title"] = json_data.get("title")
            note["content"] = json_data.get("content")
            return make_response(jsonify(message="updated note successfully!"), 200)
        else:
            return make_response(
                jsonify(message="one or more fields does not have a value!"), 422
            )

    return make_response(jsonify(message="id not found!"), 404)


@app.patch("/notes/<int:id>")
def update_note_partial(id):
    json_data = request.get_json(silent=True) or {}
    for note in notes_db:
        if note.get("id") == id:
            if json_data.get("title"):
                note["title"] = json_data.get("title")
            elif json_data.get("content"):
                note["content"] = json_data.get("content")
            else:
                note["title"] = json_data.get("title")
                note["content"] = json_data.get("content")
            return make_response(jsonify(message="updated note successfully!"), 200)

    return make_response(jsonify(message="id not found!"), 404)


@app.delete("/notes/<int:id>")
def delete_note(id):
    for note in notes_db:
        if note.get("id") == id:
            note_index = notes_db.index(note)
            notes_db.pop(note_index)
            make_response(jsonify(message="deleted notes successfully!"), 200)

    return make_response(jsonify(message="id not found!"), 404)


if __name__ == "__main__":
    app.run(debug=False)
