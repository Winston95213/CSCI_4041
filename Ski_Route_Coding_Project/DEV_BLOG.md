# Development Blog

CSCI-4041 Coding Project

### by Winston Chang 12/15

1. Ski Map Design

Originally, my ski map only contains four nodes. However, I realized that the conjunction nodes were not 
really necessary since there was only one way to continue. Therefore, 
I expanded the map to eight nodes to have more route combinations.

2. Data Structure

I decided to use OOP, which is also what I learned from my previous coding class. 
I created three classes to store the user, edge and ski map data separately.

3. Implementing the Algo

The hardest part for me was understanding the difference between new_time and distances[neighbor]. 
Eventually, I realized that both of them represent the accumulated time from the starting point, rather than the time between two adjacent nodes.

4. Ski Level Restriction

I added a condition to check the user's ski level. If the trail difficulty is higher than the user's ski level, 
then skip it. I decided not to consider the waiting time for this version.

5. Restructure the Path

Basically, I recorded the previous node to restructure the route. The logic is similar to how we use 
the next in linked list, but a backward version.

6. Testing

I plan to test the algo with different ski levels, starting points and destinations.

7. Reflection

Through this project, I have a better understanding of how Dijkstra's algorithm works and how 
it can be applied to a real-life problem. In the future, I would like to implement it with an actual ski resort map.