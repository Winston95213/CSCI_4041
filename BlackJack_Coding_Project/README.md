# BlackJack Coding Project
CSCI-4041 Coding Project 
### by Winston Chang 12/15 https://github.com/Winston95213/CSCI_4041

### Intro
That is one of the most famous and interesting Gamble game in casino. In Minnesota people who are over 
18 are allowed to play blackjack in casino. And here is a brief intro of a game. There are a player and
one dealer on the table once player have bat at least the minimum bat of the table dealer will start 
Deal two cards that are facing up for the player and Also deals Two cards for itself however one card has facing 
up and one facing down, which the player wouldn't be able to know what is Total amount of the card that the dealer have.
There are two main requirement that the player have to satisfy to win the bet. 
1. The total amount has to be greater than the  deals' score
2. The total score has to be lower than 22.
3. If the user got the BlackJack which has 21 at the beginning, then the player win

Finally, there is a final rule for the dealer is that no matter what the dealer's score has to be greater or equal than 17,
if not, they have to ask a deal in order to get to 17 or above. 

### Purpose
The goal of this project is to implement a blackjack strategy by using
dynamic programming. The algorithm will make the decision for the player
based on the player's current score and the dealer's visible card.

### Data Structure
- CARDS: Stores all possible card values.
- dealer_memo: Stores calculated expected values of the dealer.
- player_memo: Stores the maximum expected values of the player.
- hit_memo: Stores calculated expected values of hitting.

### Dynamic Programming
The algorithm calculates the expected value of two possible decisions,
which are Hit and Stand.

For Stand, the algorithm calculates all the possible cards that the dealer
might draw and calculates the expected value of the final result.

For Hit, the algorithm recursively calculates the expected value after
drawing each possible card.

After getting both expected values, the algorithm will use the decision
that has the higher expected value.

I also used dictionaries to store the results that have already been
calculated, which helps to avoid calculating the same situation multiple times.

### Game Modes
1. Manual Mode: The user can play blackjack by themselves.
2. Algorithm Mode: The computer will automatically play blackjack by
   using the dynamic programming algorithm.

For the algorithm mode, I used an infinite deck model to simplify the
calculation of card probabilities. The algorithm only considers Hit and Stand.

### Testing
I compared the dynamic programming strategy with a basic strategy that
always hits when the player's score is below 17 and stands otherwise.
The purpose is to see if dynamic programming can improve the performance
of the player.

### Conclusion
Through this project, I learned how to apply dynamic programming to
a game that involves probability and decision making. By calculating
expected values, the computer can make better decisions based on
different situations.

### Reference
Al Sweigart, The Big Book of Small Python Projects, Project 4: Blackjack.
https://inventwithpython.com/bigbookpython/project4.html

Ryan Mckenna, Deriving Perfect Strategy for Blackjack
https://www.ryanhmckenna.com/2023/06/deriving-perfect-strategy-for-blackjack.html

Elvin Zeynlli, Optimal Blackjack Strategy Through Dynamic Programming
https://www.mrzeynalli.com/blog/blackjack