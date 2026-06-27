from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# POST /events - create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()

    # title is required, so bail out with a 400 if it's missing
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # figure out the next id by looking at the highest existing one
    new_id = max((e.id for e in events), default=0) + 1
    new_event = Event(new_id, data["title"])
    events.append(new_event)

    return jsonify(new_event.to_dict()), 201

# PATCH /events/<id> - update the title of an existing event
@app.route("/events/<int:id>", methods=["PATCH"])
def update_event(id):
    data = request.get_json()
    event = next((e for e in events if e.id == id), None)

    if event is None:
        return jsonify({"error": "Event not found"}), 404

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    event.title = data["title"]
    return jsonify(event.to_dict()), 200

# DELETE /events/<id> - remove an event from the list
@app.route("/events/<int:id>", methods=["DELETE"])
def delete_event(id):
    event = next((e for e in events if e.id == id), None)

    if event is None:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)
    return jsonify({"message": f"Event {id} deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
