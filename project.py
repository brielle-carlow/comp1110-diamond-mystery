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
    return player_choice.strip().lower()==correct_suspect.strip().lower()

def display_result(is_correct, correct_suspect):
    """
    Display whether the player solved the mystery.
    """ 
    if is_correct:
        print("Congratulations! You solved the mystery!")
    else: 
      print("Wrong suspect try again. Here is another clue: A witness saw the hotel manager in the elevator.")
    get_player_choice()
    if is_correct:
        print("Congratulations! You solved the mystery!")
    else:
        print("CASE STILL UNSOLVED. Sorry! You accused the wrong person.")
    
        
def main():
    """
    Run the necklace mystery game.
    """
    print("Welcome to The Missing Necklace!")
    print("There are three suspects. Can you figure out who stole the necklace?")

    correct_suspect = "Merilin"

    player_choice = get_player_choice()

    is_correct = check_answer(player_choice, correct_suspect)

    display_result(is_correct, correct_suspect)


if __name__ == "__main__":
    main()
