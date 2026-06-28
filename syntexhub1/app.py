from flask import Flask, render_template, request, jsonify
from astar import AStarSolver

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():

    data = request.get_json()

    maze = data["maze"]
    start = tuple(data["start"])
    goal = tuple(data["goal"])

    solver = AStarSolver(maze)
    path = solver.solve(start, goal)

    return jsonify({"path": path})

if __name__ == "__main__":
    app.run(debug=True)