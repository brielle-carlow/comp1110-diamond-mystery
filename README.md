# Group 18- COMP1110- Diamond Mystery

# Team members
-Merilin Reyes
-Brielle Carlow
-Mehak Shabbir

## Description

The Diamond Mystery is a text-based mystery game where the player must solve the mystery of a stolen diamond necklace by identifying the correct suspect.

The game introduces the player to three suspects, their jobs, and their statements. The player can review the available information before making a decision about who stole the necklace.

The goal is to identify the correct culprit, Merilin.

# How to Play:
1. Read Sarah's statement about when she last saw her necklace.
2. Review the three suspects and their statements.
3. Read the clues discovered around the hotel.
4. Enter the name of the suspect you believe stole the necklace.
5. If your first answer is incorrect, you will receive another clue and get one more chance to solve the mystery.

The player wins by correctly identifying the hotel manager, Merilin, as the thief.

## Suspects
The game includes three suspects:

- **Merilin:** Hotel manager who claims she was busy working in her office.
- **Brielle:** Hotel guest who claims she was relaxing by the pool.
- **Mehak:** Security guard who claims she was patrolling the hotel lobby.
   
# An example would be:
If the player correctly identifies Merilin as the thief, the game displays:
Congratulations! You solved the mystery!

If the payer guesses incorrectly the first time, the game displays:
Wrong suspect try again. Here is another clue: A witness saw the hotel manager in the elevator.
Who do you think stole the necklace?

If the player guesses incorrectly twice, the game displays:
CASE STILL UNSOLVED. Sorry! You accused the wrong person.
The game then reveals the correct suspect.

## Functions
Merilin: 
- create_suspects: simply creates the names, jobs, and statements of the suspects.
- display_suspects: displays the job, statement and name of each suspect.
- victim_statement: displays the victim's statement.

Brielle:
- get_player_choice: Asks the player to enter the name of the person they think stole the necklace.
- check_answer: Checks whether the player's answer matches the correct culprit.
- display_result: Displays whether the player solved the mystery or chose the wrong suspect.

Mehak:
- create_clues: Creates the list of clues found in the hotel. Each clue points to one suspect.
- display_clues: Displays all the clues for the player to examine.
- get_clues_for_suspect: Returns only the clues that point to a specific suspect.
