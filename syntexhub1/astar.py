# astar.py

import heapq


class AStarSolver:
    def __init__(self, maze):
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])

    def heuristic(self, current, goal):
        return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

    def get_neighbors(self, node):
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        neighbors = []

        for dx, dy in directions:
            new_row = node[0] + dx
            new_col = node[1] + dy

            if (
                0 <= new_row < self.rows and
                0 <= new_col < self.cols and
                self.maze[new_row][new_col] == 0
            ):
                neighbors.append((new_row, new_col))

        return neighbors

    def reconstruct_path(self, came_from, current):
        path = [current]

        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()
        return path

    def solve(self, start, goal):

        open_set = []

        heapq.heappush(
            open_set,
            (
                self.heuristic(start, goal),
                start
            )
        )

        came_from = {}

        g_score = {
            start: 0
        }

        f_score = {
            start: self.heuristic(start, goal)
        }

        visited = set()

        while open_set:

            current = heapq.heappop(open_set)[1]

            if current == goal:
                return self.reconstruct_path(
                    came_from,
                    current
                )

            visited.add(current)

            for neighbor in self.get_neighbors(current):

                tentative_g = g_score[current] + 1

                if (
                    neighbor not in g_score or
                    tentative_g < g_score[neighbor]
                ):

                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g

                    f_score[neighbor] = (
                        tentative_g +
                        self.heuristic(
                            neighbor,
                            goal
                        )
                    )

                    if neighbor not in visited:

                        heapq.heappush(
                            open_set,
                            (
                                f_score[neighbor],
                                neighbor
                            )
                        )

        return None