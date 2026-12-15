
import heapq


# User information
class User:
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill


# Ski trail or lift
class Edge:
    def __init__(self, destination, time, difficulty,
                 wait_time=0, is_open=True):

        self.destination = destination
        self.time = time
        self.difficulty = difficulty
        self.wait_time = wait_time
        self.is_open = is_open


# Ski resort map
class SkiResort:
    def __init__(self):
        self.graph = {
            "A": [
                Edge("B", 2, 1),
                Edge("C", 5, 2)
            ],

            "B": [
                Edge("C", 2, 2),
                Edge("D", 5, 1),
                Edge("E", 4, 2)
            ],

            "C": [
                Edge("E", 1, 2),
                Edge("F", 3, 1)
            ],

            "D": [
                Edge("E", 3, 1),
                Edge("G", 4, 1)
            ],

            "E": [
                Edge("F", 2, 2),
                Edge("G", 3, 1),
                Edge("H", 3, 3)
            ],

            "F": [
                Edge("H", 4, 1)
            ],

            "G": [
                Edge("H", 5, 1),
                Edge("A", 6, 0, 10)
            ],

            "H": [
                Edge("A", 5, 0, 4)
            ]
        }


# Modified Dijkstra's algorithm
def dijkstra(graph, start, end, user):

    distance = {}
    previous = {}
    queue = [(0, start)]  # (distance, node), which the initial distance from the starting point

    for node in graph:
        distance[node] = float('inf')
        previous[node] = None

    distance[start] = 0

    for edge in graph[distance]:



# temp test case

resort = SkiResort()
user = User("Winston", 3)

dijkstra(resort.graph, "A", "H", user)
