# Group 18- COMP1110- Diamond Mystery

# Team members
-Merilin Reyes
-Brielle Carlow
-Mehak Shabbir

## Description

The Diamond Mystery is a text-based mystery game where the player must solve the mystery of a stolen diamond necklace by identifying the correct suspect.

The game introduces the player to three suspects, their jobs, and their statements. The player can review the available information before making a decision about who stole the necklace.

The goal is to identify the correct culprit, Merilin.

How to play:
1. Run the program.
2. Read the victim's statement and review the suspects.
3. Examine the clues provided.
4. Enter the name of the person you believe stole the diamond necklace.
5. The game will tell you whether your answer is correct.
   
An example would be:
User input:
- the culprit: Brielle

expect output:
- CASE UNSOLVED. Sorry! That is not the correct suspect. You accused the wrong person.

User input:
- the culprit: Merilin

expect output:
- Congratulations! You solved the mystery!

## Functions
- create_suspects: simply creates the names, jobs, and statements of the suspects.
- display_suspects: displays the job, statement and name of each suspect.
- victim_statement: displays the victim's statement.
- get_player_choice: Asks the player to enter the name of the person they think stole the necklace.
- check_answer: Checks whether the player's answer matches the correct culprit.
- display_result: Displays whether the player solved the mystery or chose the wrong suspect.
- create_clues: Creates the list of clues found in the hotel. Each clue points to one suspect.
- display_clues: Displays all the clues for the player to examine.
- get_clues_for_suspect: Returns only the clues that point to a specific suspect.
