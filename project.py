class Suspect:
    """
    Represent a suspect in the mystery
    """
    def __init__(self, name, job, statement):
        self.name = name
        self.job = job
        self.statement = statement
    
def main():
    """
    Run the necklace mystery game.
    """
    print("Welcome to The Missing Diamond Necklace!")
    print("There are three suspects. Can you figure out who stole Sarah's diamond necklace?")

    print(victim_statement(
        "Sarah",
        "I left my necklace on the night stand before I went shopping and when I returned it was no longer there."
    ))

    suspects = create_suspects()
    display_suspects(suspects)

    clues = create_clues()
    display_clues(clues)

    correct_suspect = "Merilin"

    player_choice = get_player_choice()

    is_correct = check_answer(player_choice, correct_suspect)

    display_result(is_correct, correct_suspect)
#merilin
def create_suspects():
    """Creates a list of suspects with their names, jobs, and statements."""
    merilin = Suspect("Merilin", "Hotel manager", "I was busy all day in my office doing paper work.")
    brielle = Suspect("Brielle", "Guest", "I was relaxing by the pool while I waited for Sarah to return.")
    mehak = Suspect("Mehak", "Security", "I was patrolling around the lobby, I greeted sarah on her way out and when she returned.")
    return [merilin, brielle, mehak]

def display_suspects(suspects):
    """Displays the list of suspects with their details."""
    print("Suspects are:")
    for suspect in suspects:
        print(f"{suspect.name}, {suspect.job}, {suspect.statement}")

def victim_statement(name, statement):
    return (f"{name}'s statement is \"{statement}\"")

#mehak
def create_clues():
    clues = [
        {"description": "Clue 1: A Hotel master-key card was used to open Sarah's room.", "points_to": "merilin"},
        {"description": "Clue 2: Wet footprints down the hall near Sarah's room.", "points_to": "brielle"},
        {"description": "Clue 3: A security key found in the lobby.", "points_to": "mehak"},
    ]
    return clues

def display_clues(clues):
    print("\n--- CLUES FOUND ---")
    for clue in clues:
        print(clue["description"])

def get_clues_for_suspect(clues, suspect_name):
    result = []
    for clue in clues:
        if clue["points_to"].lower() == suspect_name.lower():
            result.append(clue["description"])
    return result
    
#brielle work
def get_player_choice():
    """
    Ask the player to enter the name of the suspect.
    """
    choice = input("Who do you think stole the necklace? ")
    return choice
    
def check_answer(player_choice, correct_suspect):
    """
    Check whether the player's chosen suspect is correct.
    """
    return player_choice.strip().lower()== correct_suspect.strip().lower()

def display_result(is_correct, correct_suspect):
    """
    Display whether the player solved the mystery.
    """ 
    if is_correct:
        print("Congratulations! You solved the mystery!")
    else:
        print("Wrong suspect try again. Here is another clue: A witness saw the hotel manager in the elevator.")
        second_choice = input ("Who do you think stole the necklace?")
        if check_answer(second_choice, correct_suspect):
            print("Congratulations! You solved the mystery!")
        else:
            print("CASE STILL UNSOLVED. Sorry! You accused the wrong person.")
            print("The necklace was stolen by", correct_suspect)

if __name__ == "__main__":
    main()
