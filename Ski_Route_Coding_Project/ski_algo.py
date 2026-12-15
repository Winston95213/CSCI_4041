
import heapq


# User information
class User:
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill


# Ski trail or lift
class Edge:
    def __init__(self, destination, time, difficulty,):

        self.destination = destination
        self.time = time
        self.difficulty = difficulty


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
                Edge("A", 6, 0)
            ],

            "H": [
                Edge("A", 5, 0)
            ]
        }


# Modified Dijkstra's algorithm
def dijkstra(graph, start, end, user):

    #  init every variable
    distances = {}
    previous = {}
    queue = [(0, start)]  # (distance, node), which the initial distance from the starting point

    # given all variable an init number, instancelization
    for node in graph:
        distances[node] = float('inf')  # state everything as infinite
        previous[node] = None

    distances[start] = 0

    while queue:

        current_time, current_node = heapq.heappop(queue)
        # check for each interation
        print(current_time, current_node)

        for edge in graph[current_node]:

            if edge.difficulty > user.skill:  # skills and difficulty restriction
                continue

            neighbor = edge.destination  # find out all the adjacent node that nearby the current node.

            new_time = current_time + edge.time  # the time to travel to the next node

            if new_time < distances[neighbor]:  # if the new route is faster than original, use the new route
                distances[neighbor] = new_time
                previous[neighbor] = current_node

                heapq.heappush(queue, (new_time, neighbor))  # update to the queue

    if distances[end] == float("inf"):
        return [], float("inf")

    path = []
    current = end

    #  add the node reversely to the path
    while current is not None:
        path.append(current)
        current = previous[current]  # move to the previous node

    path.reverse()

    return path, distances[end]


resort = SkiResort()

user1 = User("Alex", 1)
user2 = User("Sam", 2)
user3 = User("Winston", 3)

# Test 1: Beginner
assert dijkstra(resort.graph, "A", "H", user1)[1] == 16

# Test 2: Intermediate
assert dijkstra(resort.graph, "A", "H", user2)[1] == 11

# Test 3: Advanced
assert dijkstra(resort.graph, "A", "H", user3)[1] == 8

# Test 4: Different destination
assert dijkstra(resort.graph, "A", "D", user3) == (["A", "B", "D"], 7)


print("All tests passed!")
