# Ski Resort Route Planner 
### CSCI-4041  Coding Project
by Winston Chang 12/15 https://github.com/Winston95213/CSCI_4041

### Introduction
As the huge snowboarding lover, developing an ski route planner also is such of my
dream. With this opportunity, I want to apply what  I learn from the algo course and the
coding class to implement the ski route planner. Basically, I was implementing the 
programmer that the goal is to find out the fastest route without using trail that is above 
the user's ski level. 

### Ski Level
- 1: Green trail
- 2: Blue trail
- 3: Black trail


### Data Structure
- User: Stores the user's name and skill level.
- Edge: Stores the destination, time, and trail difficulty.
- SkiResort: Stores the graph using an adjacency list.

### Algorithm

The program uses Dijkstra's algorithm and a priority queue to find the fastest route. 

1. The algo, first checks can the user's skill level and check if they can ski on the certain trail or not.
If the difficulty is higher than the user ski's level than skip it.
2. The algo start from the starting point, and check all adjacent nodes. For example, if the B and C is nearby the
starting point A. 
3. Check if the time to the new node is shorter than the recorded time. (If it's the new node the time should be infinity) 
4. Then document that the distance from the starting point to the new node. And meanwhile recording the previous node. 
5. Once the algo got every route flow. Apply the end and by using the previous to restructure the path. Basically like how 
we use the next in linked list, but a backward version.
6. Return the path and the distance. 

### Time and Space Complexity

- Time complexity: O((V + E) log V)
- Space complexity: O(V + E)

V represents the number of nodes, and E represents
the number of edges.