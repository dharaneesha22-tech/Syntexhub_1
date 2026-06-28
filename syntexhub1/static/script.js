async function solveMaze() {

    const mazeText = document
        .getElementById("maze")
        .value
        .trim();

    const maze = mazeText
        .split("\n")
        .map(row =>
            row.trim().split(/\s+/).map(Number)
        );

    const start = [
        parseInt(document.getElementById("sr").value),
        parseInt(document.getElementById("sc").value)
    ];

    const goal = [
        parseInt(document.getElementById("gr").value),
        parseInt(document.getElementById("gc").value)
    ];

    const response = await fetch("/solve", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            maze: maze,
            start: start,
            goal: goal
        })

    });

    const data = await response.json();

    if (data.path) {

        document.getElementById("result").innerHTML =
            "Shortest Path\n\n" +
            JSON.stringify(data.path, null, 2) +
            "\n\nPath Length : " + (data.path.length - 1);

    } else {

        document.getElementById("result").innerHTML =
            "No Path Found.";

    }

}